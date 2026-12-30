<?php

declare(strict_types=1);

namespace Gigstack\Pagination;

use ArrayIterator;
use Countable;
use IteratorAggregate;
use Traversable;

/**
 * @implements IteratorAggregate<int, mixed>
 */
final class Page implements IteratorAggregate, Countable
{
    /** @var list<mixed> */
    public readonly array $data;
    public readonly bool $hasMore;
    public readonly ?string $next;
    public readonly ?string $nextCursor;
    public readonly ?int $totalResults;
    public readonly ?int $found;
    public readonly ?int $page;
    public readonly ?int $perPage;
    public readonly string $style;
    /** @var array<string, mixed> */
    public readonly array $meta;
    /** @var array<string, mixed> */
    public readonly array $raw;

    /**
     * @param list<mixed>          $data
     * @param array<string, mixed> $meta
     * @param array<string, mixed> $raw
     */
    public function __construct(
        array $data,
        bool $hasMore = false,
        ?string $next = null,
        ?string $nextCursor = null,
        ?int $totalResults = null,
        ?int $found = null,
        ?int $page = null,
        ?int $perPage = null,
        string $style = 'next',
        array $meta = [],
        array $raw = [],
    ) {
        $this->data = $data;
        $this->hasMore = $hasMore;
        $this->next = $next;
        $this->nextCursor = $nextCursor;
        $this->totalResults = $totalResults;
        $this->found = $found;
        $this->page = $page;
        $this->perPage = $perPage;
        $this->style = $style;
        $this->meta = $meta;
        $this->raw = $raw;
    }

    /**
     * Build a Page preserving all top-level (and nested container) pagination metadata.
     *
     * @param array<string, mixed> $body
     */
    public static function fromResponse(array $body, string $style = 'next'): self
    {
        $source = $body;
        $items = [];

        if (isset($body['data']) && is_array($body['data'])) {
            if (array_is_list($body['data'])) {
                $items = $body['data'];
            } elseif (isset($body['data']['items']) && is_array($body['data']['items']) && array_is_list($body['data']['items'])) {
                $items = $body['data']['items'];
                /** @var array<string, mixed> $nested */
                $nested = $body['data'];
                $source = array_merge($body, $nested);
            } elseif (isset($body['data']['data']) && is_array($body['data']['data']) && array_is_list($body['data']['data'])) {
                $items = $body['data']['data'];
                /** @var array<string, mixed> $nested */
                $nested = $body['data'];
                $source = array_merge($body, $nested);
            }
        } elseif (isset($body['items']) && is_array($body['items']) && array_is_list($body['items'])) {
            $items = $body['items'];
        }

        $next = isset($source['next']) && is_scalar($source['next']) && (string) $source['next'] !== ''
            ? (string) $source['next']
            : null;
        $nextCursor = isset($source['next_cursor']) && is_scalar($source['next_cursor']) && (string) $source['next_cursor'] !== ''
            ? (string) $source['next_cursor']
            : null;
        $totalResults = isset($source['total_results']) && is_numeric($source['total_results'])
            ? (int) $source['total_results']
            : null;
        $found = isset($source['found']) && is_numeric($source['found'])
            ? (int) $source['found']
            : null;
        $page = isset($source['page']) && is_numeric($source['page'])
            ? (int) $source['page']
            : null;
        $perPage = isset($source['per_page']) && is_numeric($source['per_page'])
            ? (int) $source['per_page']
            : null;

        if (isset($source['has_more'])) {
            $hasMore = (bool) $source['has_more'];
        } elseif ($style === 'cursor') {
            $hasMore = $nextCursor !== null;
        } elseif ($style === 'next' || $style === 'starting_after') {
            $hasMore = $next !== null;
        } elseif ($style === 'page' && $found !== null && $page !== null && $perPage !== null && $perPage > 0) {
            $hasMore = ($page * $perPage) < $found;
        } else {
            $hasMore = false;
        }

        $knownKeys = [
            'data',
            'items',
            'has_more',
            'next',
            'next_cursor',
            'total_results',
            'found',
            'page',
            'per_page',
            'success',
            'message',
            'timestamp',
        ];
        $meta = [];
        foreach ($source as $k => $v) {
            if (!in_array($k, $knownKeys, true)) {
                $meta[$k] = $v;
            }
        }

        return new self(
            data: $items,
            hasMore: $hasMore,
            next: $next,
            nextCursor: $nextCursor,
            totalResults: $totalResults,
            found: $found,
            page: $page,
            perPage: $perPage,
            style: $style,
            meta: $meta,
            raw: $body,
        );
    }

    public function count(): int
    {
        return count($this->data);
    }

    public function isEmpty(): bool
    {
        return $this->data === [];
    }

    /**
     * @return Traversable<int, mixed>
     */
    public function getIterator(): Traversable
    {
        return new ArrayIterator($this->data);
    }
}
