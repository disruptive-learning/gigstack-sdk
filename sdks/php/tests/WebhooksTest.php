<?php

declare(strict_types=1);

namespace Gigstack\Tests;

use Gigstack\Exception\WebhookSignatureException;
use Gigstack\Webhooks;
use PHPUnit\Framework\TestCase;

final class WebhooksTest extends TestCase
{
    /** @var array<string, mixed> */
    private static array $vectors;

    public static function setUpBeforeClass(): void
    {
        $path = dirname(__DIR__, 3) . '/spec/test-vectors.json';
        $raw = file_get_contents($path);
        self::assertIsString($raw);
        $decoded = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        self::assertIsArray($decoded);
        /** @var array<string, mixed> $decoded */
        self::$vectors = $decoded['webhooks'];
    }

    public function testSchemeAStandardVectorVerification(): void
    {
        /** @var array<string, mixed> $a */
        $a = self::$vectors['scheme_a_standard'];
        /** @var array<string, string> $headers */
        $headers = $a['headers'];

        // Exact vector passes via both verifyStandardSignature and auto-detect verifySignature
        self::assertTrue(Webhooks::verifyStandardSignature(
            (string) $a['payload'],
            $headers,
            (string) $a['secret'],
            (int) $a['tolerance_seconds'],
            (int) $a['valid_now'],
        ));

        self::assertTrue(Webhooks::verifySignature(
            (string) $a['payload'],
            array_change_key_case($headers, CASE_LOWER),
            (string) $a['secret'],
            (int) $a['tolerance_seconds'],
            (int) $a['valid_now'],
        ));

        // constructEvent returns decoded payload
        $event = Webhooks::constructEvent(
            (string) $a['payload'],
            $headers,
            (string) $a['secret'],
            (int) $a['tolerance_seconds'],
            (int) $a['valid_now'],
        );
        self::assertSame('invoice.created', $event['type'] ?? null);
    }

    public function testSchemeARotationAndCompleteWhsecSecretRequirement(): void
    {
        /** @var array<string, mixed> $a */
        $a = self::$vectors['scheme_a_standard'];

        $rotatedHeaders = [
            'Webhook-Id' => (string) $a['webhook_id'],
            'Webhook-Timestamp' => (string) $a['timestamp'],
            'Webhook-Signature' => (string) $a['rotated_signature_header'],
        ];

        // Matches primary secret AND rotated secret in space-separated header
        self::assertTrue(Webhooks::verifyStandardSignature(
            (string) $a['payload'],
            $rotatedHeaders,
            (string) $a['secret'],
            (int) $a['tolerance_seconds'],
            (int) $a['valid_now'],
        ));
        self::assertTrue(Webhooks::verifyStandardSignature(
            (string) $a['payload'],
            $rotatedHeaders,
            (string) $a['rotated_secret'],
            (int) $a['tolerance_seconds'],
            (int) $a['valid_now'],
        ));

        // Stripping whsec_ MUST fail (proves full UTF-8 whsec_ secret is used as HMAC key)
        $stripped = substr((string) $a['secret'], strlen('whsec_'));
        $this->expectException(WebhookSignatureException::class);
        Webhooks::verifyStandardSignature(
            (string) $a['payload'],
            (array) $a['headers'],
            $stripped,
            (int) $a['tolerance_seconds'],
            (int) $a['valid_now'],
        );
    }

    public function testSchemeAReplayToleranceAndInvalidSignature(): void
    {
        /** @var array<string, mixed> $a */
        $a = self::$vectors['scheme_a_standard'];
        /** @var array<string, string> $headers */
        $headers = $a['headers'];

        // Expired timestamp fails
        try {
            Webhooks::verifyStandardSignature(
                (string) $a['payload'],
                $headers,
                (string) $a['secret'],
                (int) $a['tolerance_seconds'],
                (int) $a['expired_now'],
            );
            self::fail('Expected WebhookSignatureException on expired timestamp');
        } catch (WebhookSignatureException $e) {
            self::assertStringContainsString('tolerance', $e->getMessage());
        }

        // Tolerance = 0 disables replay window check
        self::assertTrue(Webhooks::verifyStandardSignature(
            (string) $a['payload'],
            $headers,
            (string) $a['secret'],
            0,
            (int) $a['expired_now'],
        ));

        // Invalid signature fails
        $badHeaders = array_merge($headers, ['Webhook-Signature' => (string) $a['invalid_signature']]);
        $this->expectException(WebhookSignatureException::class);
        Webhooks::verifyStandardSignature(
            (string) $a['payload'],
            $badHeaders,
            (string) $a['secret'],
            (int) $a['tolerance_seconds'],
            (int) $a['valid_now'],
        );
    }

    public function testSchemeBLegacyVectorVerification(): void
    {
        /** @var array<string, mixed> $b */
        $b = self::$vectors['scheme_b_legacy'];
        /** @var array<string, string> $headers */
        $headers = $b['headers'];

        self::assertTrue(Webhooks::verifyLegacySignature((string) $b['payload'], $headers, (string) $b['secret']));
        self::assertTrue(Webhooks::verifySignature(
            (string) $b['payload'],
            array_change_key_case($headers, CASE_LOWER),
            (string) $b['secret'],
        ));

        $event = Webhooks::constructEvent((string) $b['payload'], $headers, (string) $b['secret']);
        self::assertSame('sat.invoice.synced', $event['event'] ?? null);

        // Invalid legacy signature fails
        $badHeaders = ['X-Gigstack-Signature' => (string) $b['invalid_signature']];
        $this->expectException(WebhookSignatureException::class);
        Webhooks::verifyLegacySignature((string) $b['payload'], $badHeaders, (string) $b['secret']);
    }

    public function testMissingHeadersThrowsWebhookSignatureException(): void
    {
        $this->expectException(WebhookSignatureException::class);
        Webhooks::verifySignature('{}', [], 'whsec_test');
    }
}
