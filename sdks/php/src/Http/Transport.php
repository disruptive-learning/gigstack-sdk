<?php

declare(strict_types=1);

namespace Gigstack\Http;

use Closure;
use Gigstack\Config;
use Gigstack\Exception\ApiException;
use Gigstack\Exception\AuthenticationException;
use Gigstack\Exception\ConnectionException;
use Gigstack\Exception\ErrorParser;
use Gigstack\Exception\GigstackException;
use Gigstack\Exception\RateLimitException;
use Gigstack\Exception\ValidationException;
use Gigstack\Files\FileUpload;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;
use Gigstack\Version;
use JsonException;

final class Transport
{
    public const AUTH_BEARER = 'bearer';
    public const AUTH_NONE = 'none';
    public const AUTH_OAUTH2_PUBLIC = 'oauth2_public';

    public const UNWRAP_DATA = 'data';
    public const UNWRAP_PAGE = 'page';
    public const UNWRAP_RAW = 'raw';

    public const MAX_BACKOFF_MS = 30000;

    public readonly Config $config;
    private readonly HttpClientInterface $httpClient;
    /** @var Closure(int): void */
    private readonly Closure $sleeper;
    /** @var Closure(): int */
    private readonly Closure $jitterProvider;

    /**
     * @param (callable(int): void)|null $sleeper        Sleeps for N milliseconds (injectable for zero-sleep tests)
     * @param (callable(): int)|null     $jitterProvider Returns jitter in [0, 250] ms (injectable for deterministic tests)
     */
    public function __construct(
        Config $config,
        ?HttpClientInterface $httpClient = null,
        ?callable $sleeper = null,
        ?callable $jitterProvider = null,
    ) {
        $this->config = $config;
        $this->httpClient = $httpClient ?? new CurlHttpClient();
        $this->sleeper = $sleeper !== null
            ? Closure::fromCallable($sleeper)
            : static function (int $ms): void {
                if ($ms > 0) {
                    usleep($ms * 1000);
                }
            };
        $this->jitterProvider = $jitterProvider !== null
            ? Closure::fromCallable($jitterProvider)
            : static fn (): int => random_int(0, 250);
    }

    /**
     * Validate and URL-encode a single path parameter, blocking traversal and injection attacks.
     */
    public static function encodePathParam(string $value, string $paramName = 'id'): string
    {
        if ($value === '') {
            throw new ValidationException(sprintf('Path parameter "%s" must not be empty.', $paramName));
        }

        if ($value === '.' || $value === '..' || str_contains($value, '..')) {
            throw new ValidationException(sprintf('Path parameter "%s" contains forbidden path traversal.', $paramName));
        }

        if (stripos($value, '%2e') !== false) {
            throw new ValidationException(sprintf('Path parameter "%s" contains forbidden encoded dot sequence.', $paramName));
        }

        if (
            str_contains($value, '/')
            || str_contains($value, '\\')
            || str_contains($value, '?')
            || str_contains($value, '#')
        ) {
            throw new ValidationException(sprintf('Path parameter "%s" contains forbidden URL delimiter characters.', $paramName));
        }

        if (preg_match('/[\x00-\x1F\x7F]/', $value) === 1) {
            throw new ValidationException(sprintf('Path parameter "%s" contains forbidden control characters.', $paramName));
        }

        return rawurlencode($value);
    }

    /**
     * Send an API request and return the unwrapped response (data / Page / raw).
     *
     * @param array<string, mixed>      $query
     * @param array<string, mixed>|null $body
     */
    public function request(
        string $method,
        string $relativePath,
        array $query = [],
        ?array $body = null,
        ?RequestOptions $options = null,
        string $auth = self::AUTH_BEARER,
        ?string $contentType = null,
        string $unwrapMode = self::UNWRAP_DATA,
        ?string $paginationStyle = null,
    ): mixed {
        $response = $this->sendRaw(
            method: $method,
            relativePath: $relativePath,
            query: $query,
            body: $body,
            options: $options,
            auth: $auth,
            contentType: $contentType,
        );

        return $this->decodeAndUnwrap($response, $unwrapMode, $paginationStyle);
    }

    /**
     * Send an API request and return the raw HttpResponse (after auth, validation, retries,
     * redirect blocking, and error status checking).
     *
     * @param array<string, mixed>      $query
     * @param array<string, mixed>|null $body
     */
    public function sendRaw(
        string $method,
        string $relativePath,
        array $query = [],
        ?array $body = null,
        ?RequestOptions $options = null,
        string $auth = self::AUTH_BEARER,
        ?string $contentType = null,
    ): HttpResponse {
        $upperMethod = strtoupper($method);

        // Enforce client-side Bearer auth check before hitting the network.
        if ($auth === self::AUTH_BEARER && ($this->config->apiKey === null || $this->config->apiKey === '')) {
            throw new AuthenticationException(
                'An API key is required for this endpoint. Pass apiKey to GigstackClient or set GIGSTACK_API_KEY.'
            );
        }

        // Merge query from method + RequestOptions.
        $mergedQuery = $query;
        if ($options !== null && $options->query !== []) {
            foreach ($options->query as $k => $v) {
                if ($k === 'team' && isset($mergedQuery['team']) && (string) $mergedQuery['team'] !== (string) $v) {
                    throw new ValidationException('Conflicting team parameter values between query and RequestOptions.');
                }
                $mergedQuery[$k] = $v;
            }
        }

        // Connect team conflict check & injection.
        $effectiveTeam = ($options !== null && $options->team !== null)
            ? $options->team
            : ($auth === self::AUTH_BEARER ? $this->config->team : null);
        if ($effectiveTeam !== null) {
            if (isset($mergedQuery['team']) && is_scalar($mergedQuery['team']) && (string) $mergedQuery['team'] !== '' && (string) $mergedQuery['team'] !== $effectiveTeam) {
                throw new ValidationException(
                    sprintf('Conflicting team parameter: "%s" does not match configured team "%s".', (string) $mergedQuery['team'], $effectiveTeam)
                );
            }
            if ($body !== null && isset($body['team']) && is_scalar($body['team']) && (string) $body['team'] !== '' && (string) $body['team'] !== $effectiveTeam) {
                throw new ValidationException(
                    sprintf('Conflicting team value in request body: "%s" does not match configured team "%s".', (string) $body['team'], $effectiveTeam)
                );
            }
            if (!isset($mergedQuery['team'])) {
                $mergedQuery['team'] = $effectiveTeam;
            }
        }

        $url = $this->buildUrl($relativePath, $mergedQuery);

        $allowsBody = $upperMethod !== 'GET' && $upperMethod !== 'HEAD';
        $effectiveBody = $allowsBody ? $body : null;
        $effectiveContentType = $allowsBody ? $contentType : null;

        // Build headers: defaultHeaders < options->headers < SDK-controlled headers.
        $headers = $this->buildHeaders($options, $auth, $effectiveContentType, $effectiveBody, $allowsBody);

        // Encode payload according to content type (never attach a body on GET/HEAD).
        $encodedBody = null;
        $multipart = null;

        if ($allowsBody) {
            if ($effectiveContentType === 'multipart/form-data') {
                $multipart = $this->prepareMultipart($effectiveBody ?? []);
            } elseif ($effectiveContentType === 'application/x-www-form-urlencoded') {
                $encodedBody = http_build_query($effectiveBody ?? [], '', '&', PHP_QUERY_RFC3986);
            } elseif ($effectiveBody !== null) {
                if ($effectiveContentType === 'application/json' || $effectiveBody !== []) {
                    try {
                        $encodedBody = $effectiveBody === []
                            ? '{}'
                            : json_encode($effectiveBody, JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
                    } catch (JsonException $e) {
                        throw new ValidationException('Failed to JSON-encode request body: ' . $e->getMessage(), null, 'invalid_json', null, null, [], null, $e);
                    }
                }
            }
        }

        $timeout = ($options !== null && $options->timeout !== null) ? $options->timeout : $this->config->timeout;
        $maxRetries = ($options !== null && $options->maxRetries !== null) ? $options->maxRetries : $this->config->maxRetries;
        $idempotencyKey = ($options !== null && $options->idempotencyKey !== null)
            ? $options->idempotencyKey
            : $this->findHeaderCaseInsensitive($options !== null ? $options->headers : [], 'idempotency-key');
        $retryWrites = $options !== null && $options->retryWrites;

        $httpRequest = new HttpRequest(
            method: $upperMethod,
            url: $url,
            headers: $headers,
            body: $encodedBody,
            multipart: $multipart,
            timeout: $timeout,
        );

        return $this->executeWithRetries($httpRequest, $maxRetries, $retryWrites, $idempotencyKey);
    }

    /**
     * @return array<string, mixed>
     */
    public function __debugInfo(): array
    {
        return [
            'config' => $this->config,
        ];
    }

    private function executeWithRetries(
        HttpRequest $request,
        int $maxRetries,
        bool $retryWrites,
        ?string $idempotencyKey,
    ): HttpResponse {
        $isRead = $request->method === 'GET' || $request->method === 'HEAD';
        $canRetryWrite = !$isRead && $retryWrites && $idempotencyKey !== null && $idempotencyKey !== '';

        $attempt = 0;
        while (true) {
            $attempt++;

            try {
                $response = $this->httpClient->send($request);
            } catch (ConnectionException $e) {
                if ($e->isRedirectBlocked() || !$isRead || $attempt > $maxRetries) {
                    throw $e;
                }
                $this->sleepForRetry($attempt, null);
                continue;
            }

            // Convert 3xx redirects into non-retryable ConnectionException.
            if ($response->statusCode >= 300 && $response->statusCode < 400) {
                throw new ConnectionException(
                    sprintf('HTTP redirect (%d) blocked to prevent credential leakage.', $response->statusCode),
                    true,
                    $response->statusCode,
                );
            }

            if ($response->statusCode >= 200 && $response->statusCode < 300) {
                // Guard against HTTP 200 with {"success": false}.
                if ($response->body !== '') {
                    $decoded = json_decode($response->body, true);
                    if (is_array($decoded) && array_key_exists('success', $decoded) && $decoded['success'] === false) {
                        throw ErrorParser::fromResponse($response->statusCode, $response->body, $response->headers, $decoded);
                    }
                }
                return $response;
            }

            $exception = ErrorParser::fromResponse($response->statusCode, $response->body, $response->headers);

            if ($attempt <= $maxRetries && $this->shouldRetryResponse($exception, $response->statusCode, $isRead, $canRetryWrite)) {
                $retryAfter = $exception instanceof RateLimitException ? $exception->retryAfter : null;
                $this->sleepForRetry($attempt, $retryAfter);
                continue;
            }

            throw $exception;
        }
    }

    private function shouldRetryResponse(
        GigstackException $exception,
        int $statusCode,
        bool $isRead,
        bool $canRetryWrite,
    ): bool {
        if ($statusCode === 429) {
            if ($exception instanceof RateLimitException && !$exception->isRetryable()) {
                return false;
            }
            return $isRead || $canRetryWrite;
        }

        if ($isRead && in_array($statusCode, [500, 502, 503, 504], true)) {
            return true;
        }

        if ($canRetryWrite && in_array($statusCode, [502, 503, 504], true)) {
            return true;
        }

        return false;
    }

    private function sleepForRetry(int $attempt, ?int $retryAfterSeconds): void
    {
        if ($retryAfterSeconds !== null) {
            $delayMs = min(self::MAX_BACKOFF_MS, max(0, $retryAfterSeconds * 1000));
        } else {
            $baseMs = (int) (500 * (2 ** max(0, $attempt - 1)));
            $jitterMs = max(0, ($this->jitterProvider)());
            $delayMs = min(self::MAX_BACKOFF_MS, $baseMs + $jitterMs);
        }

        ($this->sleeper)($delayMs);
    }

    /**
     * @param array<string, mixed> $query
     */
    private function buildUrl(string $relativePath, array $query): string
    {
        $cleanPath = '/' . ltrim($relativePath, '/');
        $url = $this->config->baseUrl . $cleanPath;

        // Verify resolved path stays under baseUrl path prefix (defense-in-depth).
        $parsed = parse_url($url);
        $resolvedPath = is_array($parsed) && isset($parsed['path']) ? $parsed['path'] : '';
        $expectedPrefix = $this->config->basePath !== '' ? $this->config->basePath . '/' : '/';
        if (!str_starts_with($resolvedPath, $expectedPrefix) && $resolvedPath !== $this->config->basePath) {
            throw new ValidationException('Resolved request URL escaped configured baseUrl path prefix.');
        }

        $filteredQuery = [];
        foreach ($query as $k => $v) {
            if ($v === null) {
                continue;
            }
            if (is_bool($v)) {
                $filteredQuery[$k] = $v ? 'true' : 'false';
            } else {
                $filteredQuery[$k] = $v;
            }
        }

        if ($filteredQuery !== []) {
            $qs = http_build_query($filteredQuery, '', '&', PHP_QUERY_RFC3986);
            if ($qs !== '') {
                $url .= '?' . $qs;
            }
        }

        return $url;
    }

    /**
     * @param array<string, mixed>|null $body
     * @return array<string, string>
     */
    private function buildHeaders(
        ?RequestOptions $options,
        string $auth,
        ?string $contentType,
        ?array $body,
        bool $allowsBody,
    ): array {
        $headers = [];
        $lowerIndex = [];

        $setHeader = static function (string $name, string $value) use (&$headers, &$lowerIndex): void {
            $lower = strtolower($name);
            if (isset($lowerIndex[$lower])) {
                unset($headers[$lowerIndex[$lower]]);
            }
            $headers[$name] = $value;
            $lowerIndex[$lower] = $name;
        };

        $removeHeader = static function (string $name) use (&$headers, &$lowerIndex): void {
            $lower = strtolower($name);
            if (isset($lowerIndex[$lower])) {
                unset($headers[$lowerIndex[$lower]], $lowerIndex[$lower]);
            }
        };

        $setHeader('Accept', 'application/json');

        foreach ($this->config->defaultHeaders as $name => $value) {
            $setHeader($name, $value);
        }

        if ($options !== null) {
            foreach ($options->headers as $name => $value) {
                $setHeader($name, $value);
            }
        }

        // Never allow X-Gigstack-Client (reserved for first-party MCP attribution).
        $removeHeader('x-gigstack-client');

        // SDK-controlled headers always take precedence.
        $setHeader('User-Agent', Version::USER_AGENT);

        if ($auth === self::AUTH_BEARER && $this->config->apiKey !== null) {
            $setHeader('Authorization', 'Bearer ' . $this->config->apiKey);
        } else {
            // Never leak Authorization header onto public / oauth2_public routes.
            $removeHeader('authorization');
        }

        if ($options?->idempotencyKey !== null) {
            $setHeader('Idempotency-Key', $options->idempotencyKey);
        }

        if (!$allowsBody) {
            $removeHeader('content-type');
        } elseif ($contentType === 'multipart/form-data') {
            $setHeader('Content-Type', 'multipart/form-data');
        } elseif ($contentType === 'application/x-www-form-urlencoded') {
            $setHeader('Content-Type', 'application/x-www-form-urlencoded');
        } elseif ($contentType === 'application/json' || ($body !== null && $body !== [])) {
            $setHeader('Content-Type', 'application/json');
        }

        return $headers;
    }

    /**
     * @param array<string, mixed> $fields
     * @return array<string, FileUpload|string>
     */
    private function prepareMultipart(array $fields): array
    {
        $multipart = [];
        foreach ($fields as $key => $value) {
            if ($value === null) {
                continue;
            }
            if ($value instanceof FileUpload) {
                $multipart[$key] = $value;
            } elseif (is_bool($value)) {
                $multipart[$key] = $value ? 'true' : 'false';
            } elseif (is_scalar($value)) {
                $multipart[$key] = (string) $value;
            } else {
                $encoded = json_encode($value, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
                $multipart[$key] = $encoded !== false ? $encoded : '';
            }
        }
        return $multipart;
    }

    private function decodeAndUnwrap(
        HttpResponse $response,
        string $unwrapMode,
        ?string $paginationStyle,
    ): mixed {
        if ($response->statusCode === 204 || trim($response->body) === '') {
            if ($unwrapMode === self::UNWRAP_PAGE) {
                return new Page([], false, null, null, null, null, null, null, $paginationStyle ?? 'next');
            }
            return null;
        }

        $contentType = strtolower($response->getHeader('content-type') ?? '');
        $trimmed = ltrim($response->body);

        // Non-JSON raw responses (e.g. application/xml, text/html).
        $looksJson = str_contains($contentType, 'json')
            || str_starts_with($trimmed, '{')
            || str_starts_with($trimmed, '[');

        if (!$looksJson) {
            if ($unwrapMode === self::UNWRAP_PAGE) {
                return new Page([], false, null, null, null, null, null, null, $paginationStyle ?? 'next');
            }
            return $response->body;
        }

        try {
            $decoded = json_decode($response->body, true, 512, JSON_THROW_ON_ERROR);
        } catch (JsonException $e) {
            if ($unwrapMode === self::UNWRAP_RAW) {
                return $response->body;
            }
            throw new ApiException(
                'Failed to decode JSON response from gigstack API: ' . $e->getMessage(),
                $response->statusCode,
                'invalid_json_response',
                null,
                $response->body,
                $response->headers,
                null,
                $e,
            );
        }

        if ($unwrapMode === self::UNWRAP_RAW) {
            return $decoded;
        }

        if ($unwrapMode === self::UNWRAP_PAGE) {
            if (!is_array($decoded)) {
                return new Page([], false, null, null, null, null, null, null, $paginationStyle ?? 'next');
            }
            /** @var array<string, mixed> $decoded */
            return Page::fromResponse($decoded, $paginationStyle ?? 'next');
        }

        // UNWRAP_DATA: unwrap body['data'] when key exists, otherwise return decoded body.
        if (is_array($decoded) && array_key_exists('data', $decoded)) {
            return $decoded['data'];
        }

        return $decoded;
    }

    /**
     * @param array<string, string> $headers
     */
    private function findHeaderCaseInsensitive(array $headers, string $needle): ?string
    {
        $lower = strtolower($needle);
        foreach ($headers as $k => $v) {
            if (strtolower($k) === $lower) {
                return $v;
            }
        }
        return null;
    }
}
