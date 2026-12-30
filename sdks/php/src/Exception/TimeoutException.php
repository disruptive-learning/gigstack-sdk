<?php

declare(strict_types=1);

namespace Gigstack\Exception;

use Throwable;

class TimeoutException extends GigstackException
{
    public const OUTCOME_NOT_RECEIVED = 'not_received';
    public const OUTCOME_UNKNOWN = 'unknown';

    public readonly string $outcome;

    public function __construct(
        string $message,
        string $outcome = self::OUTCOME_UNKNOWN,
        ?Throwable $previous = null,
    ) {
        parent::__construct($message, null, 'timeout', null, null, [], null, $previous);
        $this->outcome = $outcome;
    }
}
