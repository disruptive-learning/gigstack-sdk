<?php

declare(strict_types=1);

namespace Gigstack\Exception;

final class ErrorParser
{
    /**
     * Normalize all 5 gigstack API v2 wire error shapes (plus non-JSON fallback)
     * into the appropriate typed GigstackException subclass.
     *
     * @param array<string, string> $headers
     * @param array<mixed>|null     $decodedBody
     */
    public static function fromResponse(
        int $statusCode,
        string $rawBody,
        array $headers = [],
        ?array $decodedBody = null,
    ): GigstackException {
        $parsed = $decodedBody;
        if ($parsed === null && $rawBody !== '') {
            $decoded = json_decode($rawBody, true);
            if (is_array($decoded)) {
                $parsed = $decoded;
            }
        }

        [$message, $code, $details] = self::extractFields($statusCode, $rawBody, $parsed);

        if ($statusCode === 401) {
            return new AuthenticationException($message, $statusCode, $code, $details, $rawBody, $headers);
        }
        if ($statusCode === 403) {
            return new PermissionException($message, $statusCode, $code, $details, $rawBody, $headers);
        }
        if ($statusCode === 404) {
            return new NotFoundException($message, $statusCode, $code, $details, $rawBody, $headers);
        }
        if ($statusCode === 400 || $statusCode === 422) {
            return new ValidationException($message, $statusCode, $code, $details, $rawBody, $headers);
        }
        if ($statusCode === 409) {
            return new ConflictException($message, $statusCode, $code, $details, $rawBody, $headers);
        }
        if ($statusCode === 423) {
            return new LockedException($message, $statusCode, $code, $details, $rawBody, $headers);
        }
        if ($statusCode === 429) {
            $retryAfter = self::parseRetryAfter($headers);
            return new RateLimitException($message, $statusCode, $code, $details, $rawBody, $headers, null, $retryAfter);
        }

        return new ApiException($message, $statusCode, $code, $details, $rawBody, $headers);
    }

    /**
     * @param array<string, string> $headers
     */
    public static function parseRetryAfter(array $headers, ?int $now = null): ?int
    {
        $value = null;
        foreach ($headers as $name => $v) {
            if (strtolower($name) === 'retry-after') {
                $value = trim($v);
                break;
            }
        }

        if ($value === null || $value === '') {
            return null;
        }

        if (ctype_digit($value)) {
            return (int) $value;
        }

        $ts = strtotime($value);
        if ($ts === false) {
            return null;
        }

        $current = $now ?? time();
        return max(0, $ts - $current);
    }

    /**
     * @param array<mixed>|null $body
     * @return array{0: string, 1: ?string, 2: mixed}
     */
    private static function extractFields(int $statusCode, string $rawBody, ?array $body): array
    {
        if ($body === null) {
            $trimmed = trim($rawBody);
            $message = $trimmed !== '' ? $trimmed : sprintf('gigstack API request failed with HTTP %d', $statusCode);
            return [$message, null, null];
        }

        // Shape 1: Standardized API v2 { "success": false, "error": { "code", "message", "details" } }
        if (isset($body['error']) && is_array($body['error'])) {
            $errObj = $body['error'];
            $code = isset($errObj['code']) && is_string($errObj['code']) && $errObj['code'] !== ''
                ? $errObj['code']
                : null;
            $message = isset($errObj['message']) && is_string($errObj['message']) && $errObj['message'] !== ''
                ? $errObj['message']
                : ($code ?? sprintf('gigstack API request failed with HTTP %d', $statusCode));
            $details = $errObj['details'] ?? ($body['data'] ?? null);
            return [$message, $code, $details];
        }

        // Shape 4: CFDI / PAC stamping error { "message": { "error": "...", "code": "CFDI40143" } }
        if (isset($body['message']) && is_array($body['message']) && !array_is_list($body['message'])) {
            $msgObj = $body['message'];
            $code = isset($msgObj['code']) && (is_string($msgObj['code']) || is_int($msgObj['code']))
                ? (string) $msgObj['code']
                : null;
            $message = isset($msgObj['error']) && is_string($msgObj['error']) && $msgObj['error'] !== ''
                ? $msgObj['error']
                : (isset($msgObj['message']) && is_string($msgObj['message'])
                    ? $msgObj['message']
                    : (json_encode($msgObj, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES) ?: sprintf('HTTP %d', $statusCode)));
            $details = $msgObj['details'] ?? $msgObj;
            return [$message, $code, $details];
        }

        // Shape 3b: Legacy validator message array { "message": ["field x is required"] }
        if (isset($body['message']) && is_array($body['message']) && array_is_list($body['message'])) {
            $items = array_map(
                static fn (mixed $item): string => is_string($item) ? $item : (json_encode($item) ?: ''),
                $body['message'],
            );
            $joined = implode('; ', array_filter($items, static fn (string $s): bool => $s !== ''));
            $message = $joined !== '' ? $joined : sprintf('gigstack API request failed with HTTP %d', $statusCode);
            $code = isset($body['error']) && is_string($body['error']) ? $body['error'] : null;
            return [$message, $code, $body['message']];
        }

        // Shape 3a: Legacy / draft validator { "message": "Invalid body", "errors": [...] }
        if (isset($body['errors']) && is_array($body['errors'])) {
            $message = isset($body['message']) && is_string($body['message']) && $body['message'] !== ''
                ? $body['message']
                : 'Validation failed';
            $code = isset($body['error']) && is_string($body['error']) && self::looksLikeCode($body['error'])
                ? $body['error']
                : null;
            return [$message, $code, $body['errors']];
        }

        // Shape 2 & 5: Auth middleware / Gateway / Simple string / Cost mismatch
        // { "message": "...", "error"?: "token_expired", "error_description"?: "..." }
        // { "code": 401, "message": "Jwt is missing" }
        // { "error": "Files not found" }
        // { "error": "cost_mismatch", "message": "...", "data": { ... } }
        $rawError = isset($body['error']) && is_string($body['error']) && $body['error'] !== ''
            ? $body['error']
            : null;
        $rawMessage = isset($body['message']) && is_string($body['message']) && $body['message'] !== ''
            ? $body['message']
            : null;
        $rawDesc = isset($body['error_description']) && is_string($body['error_description']) && $body['error_description'] !== ''
            ? $body['error_description']
            : null;

        $code = null;
        if ($rawError !== null && ($rawMessage !== null || $rawDesc !== null || self::looksLikeCode($rawError))) {
            $code = $rawError;
        } elseif (isset($body['code']) && is_string($body['code']) && $body['code'] !== '') {
            $code = $body['code'];
        }

        $message = $rawMessage ?? $rawDesc ?? $rawError ?? sprintf('gigstack API request failed with HTTP %d', $statusCode);
        $details = $body['details'] ?? ($body['data'] ?? ($rawDesc !== null && $rawMessage !== null ? ['error_description' => $rawDesc] : null));

        return [$message, $code, $details];
    }

    private static function looksLikeCode(string $value): bool
    {
        return preg_match('/^[a-z0-9_.:-]+$/i', $value) === 1 && !str_contains($value, ' ');
    }
}
