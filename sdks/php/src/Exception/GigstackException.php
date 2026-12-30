<?php

declare(strict_types=1);

namespace Gigstack\Exception;

use RuntimeException;
use Throwable;

class GigstackException extends RuntimeException
{
    public readonly ?int $statusCode;
    public readonly ?string $errorCode;
    /** @var mixed */
    public readonly mixed $details;
    public readonly ?string $rawBody;
    /** @var array<string, string> */
    public readonly array $headers;
    public readonly ?string $requestId;

    /**
     * @param mixed                 $details
     * @param array<string, string> $headers
     */
    public function __construct(
        string $message,
        ?int $statusCode = null,
        ?string $errorCode = null,
        mixed $details = null,
        ?string $rawBody = null,
        array $headers = [],
        ?string $requestId = null,
        ?Throwable $previous = null,
    ) {
        parent::__construct($message, $statusCode ?? 0, $previous);
        $this->statusCode = $statusCode;
        $this->errorCode = $errorCode;
        $this->details = $details;
        $this->rawBody = $rawBody;
        $this->headers = self::sanitizeHeaders($headers);
        $this->requestId = $requestId ?? self::extractRequestId($headers);
    }

    /**
     * @param array<string, string> $headers
     * @return array<string, string>
     */
    private static function sanitizeHeaders(array $headers): array
    {
        $sanitized = [];
        foreach ($headers as $name => $value) {
            if (strtolower($name) === 'authorization' || strtolower($name) === 'x-forwarded-authorization') {
                $sanitized[$name] = '[REDACTED]';
            } else {
                $sanitized[$name] = $value;
            }
        }
        return $sanitized;
    }

    /**
     * @param array<string, string> $headers
     */
    private static function extractRequestId(array $headers): ?string
    {
        foreach ($headers as $name => $value) {
            $lower = strtolower($name);
            if ($lower === 'x-request-id' || $lower === 'x-correlation-id' || $lower === 'x-cloud-trace-context') {
                $trimmed = trim($value);
                if ($trimmed !== '') {
                    return $trimmed;
                }
            }
        }
        return null;
    }
}
