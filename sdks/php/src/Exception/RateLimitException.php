<?php

declare(strict_types=1);

namespace Gigstack\Exception;

use Throwable;

class RateLimitException extends GigstackException
{
    public const NON_TRANSIENT_CODES = [
        'credit_limit',
        'test_stamp_limit',
        'daily_limit_exceeded',
    ];

    public readonly ?int $retryAfter;

    /**
     * @param mixed                 $details
     * @param array<string, string> $headers
     */
    public function __construct(
        string $message,
        ?int $statusCode = 429,
        ?string $errorCode = null,
        mixed $details = null,
        ?string $rawBody = null,
        array $headers = [],
        ?string $requestId = null,
        ?int $retryAfter = null,
        ?Throwable $previous = null,
    ) {
        parent::__construct($message, $statusCode, $errorCode, $details, $rawBody, $headers, $requestId, $previous);
        $this->retryAfter = $retryAfter;
    }

    public function isRetryable(): bool
    {
        if ($this->errorCode === null) {
            return true;
        }
        return !in_array(strtolower($this->errorCode), self::NON_TRANSIENT_CODES, true);
    }
}
