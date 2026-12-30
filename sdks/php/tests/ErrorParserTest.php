<?php

declare(strict_types=1);

namespace Gigstack\Tests;

use Gigstack\Exception\ApiException;
use Gigstack\Exception\AuthenticationException;
use Gigstack\Exception\ConflictException;
use Gigstack\Exception\ErrorParser;
use Gigstack\Exception\LockedException;
use Gigstack\Exception\NotFoundException;
use Gigstack\Exception\PermissionException;
use Gigstack\Exception\RateLimitException;
use Gigstack\Exception\ValidationException;
use PHPUnit\Framework\TestCase;

final class ErrorParserTest extends TestCase
{
    public function testAllSharedErrorShapeVectors(): void
    {
        $path = dirname(__DIR__, 3) . '/spec/test-vectors.json';
        $raw = file_get_contents($path);
        self::assertIsString($raw);
        $decoded = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        self::assertIsArray($decoded);

        /** @var list<array<string, mixed>> $shapes */
        $shapes = $decoded['error_shapes'];
        self::assertNotEmpty($shapes);

        $classMap = [
            'ValidationError' => ValidationException::class,
            'AuthenticationError' => AuthenticationException::class,
            'PermissionError' => PermissionException::class,
            'NotFoundError' => NotFoundException::class,
            'ConflictError' => ConflictException::class,
            'LockedError' => LockedException::class,
            'RateLimitError' => RateLimitException::class,
            'ApiError' => ApiException::class,
        ];

        foreach ($shapes as $shape) {
            $name = (string) $shape['name'];
            $status = (int) $shape['status'];
            $bodyJson = json_encode($shape['body'], JSON_THROW_ON_ERROR);
            $expectedClass = $classMap[(string) $shape['expected_class']];

            $err = ErrorParser::fromResponse($status, $bodyJson, ['X-Request-Id' => 'req_' . $name]);

            self::assertInstanceOf($expectedClass, $err, "Class mismatch for {$name}");
            self::assertSame($status, $err->statusCode, "Status mismatch for {$name}");
            self::assertSame('req_' . $name, $err->requestId);

            if (array_key_exists('expected_code', $shape)) {
                self::assertSame($shape['expected_code'], $err->errorCode, "Error code mismatch for {$name}");
            }

            if (isset($shape['expected_message_contains']) && is_string($shape['expected_message_contains'])) {
                self::assertStringContainsString(
                    $shape['expected_message_contains'],
                    $err->getMessage(),
                    "Message mismatch for {$name}",
                );
            }

            if (array_key_exists('expected_retryable', $shape) && $err instanceof RateLimitException) {
                self::assertSame((bool) $shape['expected_retryable'], $err->isRetryable(), "Retryable mismatch for {$name}");
            }
        }
    }

    public function testAdditionalWireShapesAndStatusSubclasses(): void
    {
        // PermissionException (403) + header redaction
        $err403 = ErrorParser::fromResponse(
            403,
            '{"message":"API Key inválida."}',
            ['Authorization' => 'Bearer secret_should_be_redacted'],
        );
        self::assertInstanceOf(PermissionException::class, $err403);
        self::assertSame('API Key inválida.', $err403->getMessage());
        self::assertSame('[REDACTED]', $err403->headers['Authorization'] ?? null);

        // NotFoundException (404) with simple string error
        $err404 = ErrorParser::fromResponse(404, '{"error":"Files not found"}');
        self::assertInstanceOf(NotFoundException::class, $err404);
        self::assertSame('Files not found', $err404->getMessage());
        self::assertNull($err404->errorCode);

        // Legacy message array shape
        $errArr = ErrorParser::fromResponse(400, '{"message":["field a is required","field b invalid"]}');
        self::assertInstanceOf(ValidationException::class, $errArr);
        self::assertStringContainsString('field a is required', $errArr->getMessage());
        self::assertSame(['field a is required', 'field b invalid'], $errArr->details);

        // GCP Gateway numeric code shape
        $errGw = ErrorParser::fromResponse(401, '{"code":401,"message":"Jwt is missing"}');
        self::assertInstanceOf(AuthenticationException::class, $errGw);
        self::assertSame('Jwt is missing', $errGw->getMessage());

        // Non-JSON HTML fallback (502 proxy error)
        $errHtml = ErrorParser::fromResponse(502, '<html><body>502 Bad Gateway</body></html>');
        self::assertInstanceOf(ApiException::class, $errHtml);
        self::assertStringContainsString('502 Bad Gateway', $errHtml->getMessage());
        self::assertSame('<html><body>502 Bad Gateway</body></html>', $errHtml->rawBody);
    }

    public function testRetryAfterHeaderParsing(): void
    {
        self::assertSame(15, ErrorParser::parseRetryAfter(['Retry-After' => '15']));
        self::assertSame(0, ErrorParser::parseRetryAfter(['retry-after' => '0']));
        self::assertNull(ErrorParser::parseRetryAfter([]));

        $now = 1767225600;
        $futureDate = gmdate('D, d M Y H:i:s', $now + 45) . ' GMT';
        self::assertSame(45, ErrorParser::parseRetryAfter(['Retry-After' => $futureDate], $now));
    }
}
