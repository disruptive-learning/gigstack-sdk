<?php

declare(strict_types=1);

namespace Gigstack;

use Gigstack\Exception\ValidationException;

final class Config
{
    public const DEFAULT_TIMEOUT = 60.0;
    public const MAX_TIMEOUT = 600.0;
    public const DEFAULT_MAX_RETRIES = 2;

    public readonly ?string $apiKey;
    public readonly string $baseUrl;
    public readonly string $basePath;
    public readonly float $timeout;
    public readonly int $maxRetries;
    public readonly ?string $team;
    /** @var array<string, string> */
    public readonly array $defaultHeaders;

    /**
     * @param array<string, string> $defaultHeaders
     */
    public function __construct(
        ?string $apiKey = null,
        ?string $baseUrl = null,
        float $timeout = self::DEFAULT_TIMEOUT,
        int $maxRetries = self::DEFAULT_MAX_RETRIES,
        ?string $team = null,
        array $defaultHeaders = [],
    ) {
        $resolvedKey = $apiKey ?? self::readEnv('GIGSTACK_API_KEY');
        $this->apiKey = ($resolvedKey !== null && $resolvedKey !== '') ? $resolvedKey : null;

        $rawBaseUrl = $baseUrl ?? self::readEnv('GIGSTACK_BASE_URL') ?? Version::DEFAULT_BASE_URL;
        [$normalizedUrl, $normalizedPath] = self::validateAndNormalizeBaseUrl($rawBaseUrl);
        $this->baseUrl = $normalizedUrl;
        $this->basePath = $normalizedPath;

        if ($timeout <= 0.0 || $timeout > self::MAX_TIMEOUT || !is_finite($timeout)) {
            throw new ValidationException(
                sprintf('timeout must be a finite number between 0 and %.0f seconds.', self::MAX_TIMEOUT)
            );
        }
        $this->timeout = $timeout;

        if ($maxRetries < 0) {
            throw new ValidationException('maxRetries must be greater than or equal to 0.');
        }
        $this->maxRetries = $maxRetries;

        $resolvedTeam = $team ?? self::readEnv('GIGSTACK_TEAM');
        $this->team = ($resolvedTeam !== null && $resolvedTeam !== '') ? $resolvedTeam : null;

        $headers = [];
        foreach ($defaultHeaders as $name => $value) {
            $trimmedName = trim($name);
            if ($trimmedName === '') {
                continue;
            }
            $headers[$trimmedName] = $value;
        }
        $this->defaultHeaders = $headers;
    }

    /**
     * @return array{0: string, 1: string}
     */
    public static function validateAndNormalizeBaseUrl(string $rawUrl): array
    {
        $url = trim($rawUrl);
        if ($url === '' || preg_match('/[\s\x00-\x1F\x7F]/', $url) === 1) {
            throw new ValidationException('Invalid baseUrl: must be a valid URL without whitespace or control characters.');
        }

        $parts = parse_url($url);
        if ($parts === false || !isset($parts['scheme'], $parts['host'])) {
            throw new ValidationException('Invalid baseUrl: missing scheme or host.');
        }

        $scheme = strtolower($parts['scheme']);
        $host = strtolower($parts['host']);

        if (isset($parts['user']) || isset($parts['pass'])) {
            throw new ValidationException('Invalid baseUrl: embedded credentials are not allowed.');
        }

        if (isset($parts['query']) || str_contains($url, '?')) {
            throw new ValidationException('Invalid baseUrl: query strings are not allowed.');
        }

        if (isset($parts['fragment']) || str_contains($url, '#')) {
            throw new ValidationException('Invalid baseUrl: fragments are not allowed.');
        }

        $isLoopback = in_array($host, ['localhost', '127.0.0.1', '[::1]', '::1'], true);
        if ($scheme === 'http') {
            if (!$isLoopback) {
                throw new ValidationException(
                    'Invalid baseUrl: insecure http:// is only allowed for localhost, 127.0.0.1, or [::1].'
                );
            }
        } elseif ($scheme !== 'https') {
            throw new ValidationException('Invalid baseUrl: only https:// (or http:// on loopback) is allowed.');
        }

        $normalized = rtrim($url, '/');
        $path = isset($parts['path']) ? rtrim($parts['path'], '/') : '';

        return [$normalized, $path];
    }

    /**
     * Redact sensitive API key in var_dump() and debug output.
     *
     * @return array<string, mixed>
     */
    public function __debugInfo(): array
    {
        return [
            'apiKey' => $this->apiKey !== null ? '[REDACTED]' : null,
            'baseUrl' => $this->baseUrl,
            'timeout' => $this->timeout,
            'maxRetries' => $this->maxRetries,
            'team' => $this->team,
            'defaultHeaders' => array_keys($this->defaultHeaders),
        ];
    }

    private static function readEnv(string $name): ?string
    {
        $value = getenv($name);
        if ($value === false || $value === '') {
            return null;
        }
        return $value;
    }
}
