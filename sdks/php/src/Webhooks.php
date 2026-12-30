<?php

declare(strict_types=1);

namespace Gigstack;

use Gigstack\Exception\WebhookSignatureException;
use JsonException;

final class Webhooks
{
    public const DEFAULT_TOLERANCE_SECONDS = 300;

    /**
     * Auto-detect and verify a gigstack webhook signature (Scheme A preferred, then Scheme B legacy).
     *
     * @param array<string, string|list<string>> $headers
     * @throws WebhookSignatureException
     */
    public static function verifySignature(
        string $payload,
        array $headers,
        string $secret,
        int $toleranceSeconds = self::DEFAULT_TOLERANCE_SECONDS,
        ?int $now = null,
    ): bool {
        $normalized = self::normalizeHeaders($headers);

        $hasStandard = isset($normalized['webhook-signature'])
            || isset($normalized['webhook-id'])
            || isset($normalized['webhook-timestamp']);

        if ($hasStandard) {
            return self::verifyStandardSignature($payload, $headers, $secret, $toleranceSeconds, $now);
        }

        if (isset($normalized['x-gigstack-signature'])) {
            return self::verifyLegacySignature($payload, $headers, $secret);
        }

        throw new WebhookSignatureException(
            'Missing webhook signature headers (expected Webhook-Id/Webhook-Timestamp/Webhook-Signature or X-Gigstack-Signature).'
        );
    }

    /**
     * Verify Scheme A (Standard Svix-style) webhook signature.
     *
     * IMPORTANT: Uses the COMPLETE UTF-8 secret string including the `whsec_` prefix
     * (never strips `whsec_` and never base64-decodes the secret).
     *
     * @param array<string, string|list<string>> $headers
     * @throws WebhookSignatureException
     */
    public static function verifyStandardSignature(
        string $payload,
        array $headers,
        string $secret,
        int $toleranceSeconds = self::DEFAULT_TOLERANCE_SECONDS,
        ?int $now = null,
    ): bool {
        if ($secret === '') {
            throw new WebhookSignatureException('Webhook signing secret must not be empty.');
        }

        $normalized = self::normalizeHeaders($headers);
        $webhookId = $normalized['webhook-id'] ?? null;
        $timestampRaw = $normalized['webhook-timestamp'] ?? null;
        $signatureHeader = $normalized['webhook-signature'] ?? null;

        if ($webhookId === null || $webhookId === '' || $timestampRaw === null || $timestampRaw === '' || $signatureHeader === null || $signatureHeader === '') {
            throw new WebhookSignatureException(
                'Missing required Scheme A webhook headers (Webhook-Id, Webhook-Timestamp, Webhook-Signature).'
            );
        }

        if (preg_match('/^-?\d+$/D', $timestampRaw) !== 1) {
            throw new WebhookSignatureException('Invalid Webhook-Timestamp header: expected Unix epoch seconds.');
        }

        $timestamp = (int) $timestampRaw;
        if ($toleranceSeconds > 0) {
            $currentTime = $now ?? time();
            if (abs($currentTime - $timestamp) > $toleranceSeconds) {
                throw new WebhookSignatureException(
                    sprintf('Webhook timestamp outside tolerance window (%ds).', $toleranceSeconds)
                );
            }
        }

        $signedPayload = $webhookId . '.' . $timestampRaw . '.' . $payload;
        $expectedDigest = base64_encode(hash_hmac('sha256', $signedPayload, $secret, true));

        $tokens = preg_split('/\s+/', trim($signatureHeader)) ?: [];
        foreach ($tokens as $token) {
            if (!str_starts_with($token, 'v1,')) {
                continue;
            }
            $candidate = substr($token, 3);
            if ($candidate !== '' && hash_equals($expectedDigest, $candidate)) {
                return true;
            }
        }

        throw new WebhookSignatureException('No matching v1 signature found in Webhook-Signature header.');
    }

    /**
     * Verify Scheme B (Legacy X-Gigstack-Signature: sha256=<hex>) webhook signature
     * used by SAT & batch completion events.
     *
     * @param array<string, string|list<string>> $headers
     * @throws WebhookSignatureException
     */
    public static function verifyLegacySignature(
        string $payload,
        array $headers,
        string $secret,
    ): bool {
        if ($secret === '') {
            throw new WebhookSignatureException('Webhook signing secret must not be empty.');
        }

        $normalized = self::normalizeHeaders($headers);
        $signatureHeader = $normalized['x-gigstack-signature'] ?? null;

        if ($signatureHeader === null || $signatureHeader === '') {
            throw new WebhookSignatureException('Missing X-Gigstack-Signature header.');
        }

        $expected = 'sha256=' . hash_hmac('sha256', $payload, $secret);
        if (!hash_equals($expected, $signatureHeader)) {
            throw new WebhookSignatureException('Invalid X-Gigstack-Signature header.');
        }

        return true;
    }

    /**
     * Verify webhook signature and decode the JSON event payload.
     *
     * @param array<string, string|list<string>> $headers
     * @return array<string, mixed>
     * @throws WebhookSignatureException
     */
    public static function constructEvent(
        string $payload,
        array $headers,
        string $secret,
        int $toleranceSeconds = self::DEFAULT_TOLERANCE_SECONDS,
        ?int $now = null,
    ): array {
        self::verifySignature($payload, $headers, $secret, $toleranceSeconds, $now);

        try {
            $decoded = json_decode($payload, true, 512, JSON_THROW_ON_ERROR);
        } catch (JsonException $e) {
            throw new WebhookSignatureException('Webhook payload is not valid JSON.', null, 'invalid_json', null, null, [], null, $e);
        }

        if (!is_array($decoded)) {
            throw new WebhookSignatureException('Webhook JSON payload must decode to an object.');
        }

        /** @var array<string, mixed> $decoded */
        return $decoded;
    }

    /**
     * @param array<string, string|list<string>> $headers
     * @return array<string, string>
     */
    private static function normalizeHeaders(array $headers): array
    {
        $result = [];
        foreach ($headers as $name => $value) {
            $key = strtolower(trim($name));
            if (is_array($value)) {
                $first = $value[0] ?? '';
                $result[$key] = trim($first);
            } else {
                $result[$key] = trim($value);
            }
        }
        return $result;
    }
}
