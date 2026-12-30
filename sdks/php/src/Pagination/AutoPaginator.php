<?php

declare(strict_types=1);

namespace Gigstack\Pagination;

use Generator;

final class AutoPaginator
{
    public const STYLE_NEXT = 'next';
    public const STYLE_CURSOR = 'cursor';
    public const STYLE_PAGE = 'page';
    public const STYLE_STARTING_AFTER = 'starting_after';

    /**
     * Iterate through all items across pages for any of the 4 gigstack API v2 pagination styles,
     * preserving the caller's original query filters on every request.
     *
     * @param callable(array<string, mixed>): Page $fetchPage
     * @param array<string, mixed>                 $initialQuery
     * @return Generator<int, mixed, mixed, void>
     */
    public static function iterate(
        callable $fetchPage,
        string $style,
        array $initialQuery = [],
    ): Generator {
        $query = $initialQuery;
        $currentPage = isset($query['page']) && is_numeric($query['page']) ? (int) $query['page'] : 1;
        $seenCursors = [];

        while (true) {
            $page = $fetchPage($query);

            foreach ($page->data as $item) {
                yield $item;
            }

            if ($page->data === []) {
                return;
            }

            if ($style === self::STYLE_NEXT) {
                if (!$page->hasMore || $page->next === null || $page->next === '') {
                    return;
                }
                if (isset($seenCursors[$page->next])) {
                    return;
                }
                $seenCursors[$page->next] = true;
                $query['next'] = $page->next;
            } elseif ($style === self::STYLE_CURSOR) {
                if (!$page->hasMore || $page->nextCursor === null || $page->nextCursor === '') {
                    return;
                }
                if (isset($seenCursors[$page->nextCursor])) {
                    return;
                }
                $seenCursors[$page->nextCursor] = true;
                $query['cursor'] = $page->nextCursor;
            } elseif ($style === self::STYLE_STARTING_AFTER) {
                if (!$page->hasMore || $page->next === null || $page->next === '') {
                    return;
                }
                if (isset($seenCursors[$page->next])) {
                    return;
                }
                $seenCursors[$page->next] = true;
                $query['starting_after'] = $page->next;
            } elseif ($style === self::STYLE_PAGE) {
                if ($page->found === null && !$page->hasMore) {
                    return;
                }
                $effectivePage = $page->page ?? $currentPage;
                $effectivePerPage = $page->perPage ?? (isset($query['limit']) && is_numeric($query['limit']) ? (int) $query['limit'] : count($page->data));
                if ($page->found !== null && $effectivePerPage > 0 && ($effectivePage * $effectivePerPage) >= $page->found) {
                    return;
                }
                $currentPage = $effectivePage + 1;
                $query['page'] = $currentPage;
            } else {
                return;
            }
        }
    }
}
