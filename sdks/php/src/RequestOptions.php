<?php

declare(strict_types=1);

namespace Gigstack;

use Gigstack\Exception\ValidationException;

final class RequestOptions
{
    public const IDEMPOTENCY_KEY_PATTERN = '/^[A-Za-z0-9._:-]{8,128}$/D';

    public readonly ?string $team;
    public readonly ?string $idempotencyKey;
    public readonly ?float $timeout;
    public readonly ?int $maxRetries;
    /** @var array<string, string> */
    public readonly array $headers;
    /** @var array<string, mixed> */
    public readonly array $query;
    public readonly bool $retryWrites;

    /**
     * @param array<string, string> $headers
     * @param array<string, mixed>  $query
     */
    public function __construct(
        ?string $team = null,
        ?string $idempotencyKey = null,
        ?float $timeout = null,
        ?int $maxRetries = null,
        array $headers = [],
        array $query = [],
        bool $retryWrites = false,
    ) {
        if ($idempotencyKey !== null && preg_match(self::IDEMPOTENCY_KEY_PATTERN, $idempotencyKey) !== 1) {
            throw new ValidationException(
                'Invalid idempotencyKey: must match ^[A-Za-z0-9._:-]{8,128}$.'
            );
        }

        if ($timeout !== null && ($timeout <= 0.0 || $timeout > Config::MAX_TIMEOUT || !is_finite($timeout))) {
            throw new ValidationException(
                sprintf('timeout must be a finite number between 0 and %.0f seconds.', Config::MAX_TIMEOUT)
            );
        }

        if ($maxRetries !== null && $maxRetries < 0) {
            throw new ValidationException('maxRetries must be greater than or equal to 0.');
        }

        foreach ($headers as $name => $value) {
            if (strtolower($name) === 'idempotency-key' && preg_match(self::IDEMPOTENCY_KEY_PATTERN, $value) !== 1) {
                throw new ValidationException(
                    'Invalid Idempotency-Key header: must match ^[A-Za-z0-9._:-]{8,128}$.'
                );
            }
        }

        $this->team = ($team !== null && $team !== '') ? $team : null;
        $this->idempotencyKey = $idempotencyKey;
        $this->timeout = $timeout;
        $this->maxRetries = $maxRetries;
        $this->headers = $headers;
        $this->query = $query;
        $this->retryWrites = $retryWrites;
    }

    /**
     * @param array<string, mixed> $query
     */
    public static function withQuery(array $query): self
    {
        return new self(query: $query);
    }

    public static function withTeam(string $team): self
    {
        return new self(team: $team);
    }

    public static function withIdempotencyKey(string $idempotencyKey, bool $retryWrites = false): self
    {
        return new self(idempotencyKey: $idempotencyKey, retryWrites: $retryWrites);
    }
}
