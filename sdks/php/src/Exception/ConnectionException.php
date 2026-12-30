<?php

declare(strict_types=1);

namespace Gigstack\Exception;

use Throwable;

class ConnectionException extends GigstackException
{
    public readonly bool $redirectBlocked;

    public function __construct(
        string $message,
        bool $redirectBlocked = false,
        ?int $statusCode = null,
        ?Throwable $previous = null,
    ) {
        parent::__construct(
            $message,
            $statusCode,
            $redirectBlocked ? 'redirect_blocked' : 'connection_error',
            null,
            null,
            [],
            null,
            $previous,
        );
        $this->redirectBlocked = $redirectBlocked;
    }

    public function isRedirectBlocked(): bool
    {
        return $this->redirectBlocked;
    }
}
