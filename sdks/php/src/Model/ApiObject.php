<?php

declare(strict_types=1);

namespace Gigstack\Model;

use ArrayAccess;
use ArrayIterator;
use Countable;
use IteratorAggregate;
use JsonSerializable;
use Traversable;

/**
 * Flexible immutable-friendly value object representing any gigstack API v2 resource payload.
 *
 * Supports both array access (`$obj['id']`), magic property read (`$obj->id`),
 * JSON serialization, and `toArray()`.
 *
 * @implements ArrayAccess<string, mixed>
 * @implements IteratorAggregate<string, mixed>
 */
class ApiObject implements ArrayAccess, Countable, IteratorAggregate, JsonSerializable
{
    /** @var array<string, mixed> */
    protected array $attributes;

    /**
     * @param array<string, mixed> $attributes
     */
    public function __construct(array $attributes = [])
    {
        $this->attributes = $attributes;
    }

    /**
     * @param array<string, mixed> $attributes
     */
    public static function fromArray(array $attributes): static
    {
        /** @phpstan-ignore new.static */
        return new static($attributes);
    }

    public function get(string $key, mixed $default = null): mixed
    {
        return array_key_exists($key, $this->attributes) ? $this->attributes[$key] : $default;
    }

    public function has(string $key): bool
    {
        return array_key_exists($key, $this->attributes);
    }

    /**
     * @return array<string, mixed>
     */
    public function toArray(): array
    {
        return $this->attributes;
    }

    public function __get(string $name): mixed
    {
        return $this->attributes[$name] ?? null;
    }

    public function __isset(string $name): bool
    {
        return isset($this->attributes[$name]);
    }

    public function offsetExists(mixed $offset): bool
    {
        return array_key_exists($offset, $this->attributes);
    }

    public function offsetGet(mixed $offset): mixed
    {
        return $this->attributes[$offset] ?? null;
    }

    public function offsetSet(mixed $offset, mixed $value): void
    {
        if (is_string($offset)) {
            $this->attributes[$offset] = $value;
        }
    }

    public function offsetUnset(mixed $offset): void
    {
        unset($this->attributes[$offset]);
    }

    public function count(): int
    {
        return count($this->attributes);
    }

    /**
     * @return Traversable<string, mixed>
     */
    public function getIterator(): Traversable
    {
        return new ArrayIterator($this->attributes);
    }

    /**
     * @return array<string, mixed>
     */
    public function jsonSerialize(): array
    {
        return $this->attributes;
    }

    protected function getString(string $key): ?string
    {
        $val = $this->attributes[$key] ?? null;
        return is_string($val) ? $val : null;
    }

    protected function getFloat(string $key): ?float
    {
        $val = $this->attributes[$key] ?? null;
        return is_numeric($val) ? (float) $val : null;
    }

    protected function getBool(string $key): ?bool
    {
        $val = $this->attributes[$key] ?? null;
        return is_bool($val) ? $val : null;
    }
}
