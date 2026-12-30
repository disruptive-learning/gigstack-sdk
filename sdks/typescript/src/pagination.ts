/**
 * Pagination types and async auto-paginator covering all 4 gigstack API v2 pagination styles:
 * - `next` (18 endpoints)
 * - `cursor` (14 endpoints)
 * - `page` (7 endpoints)
 * - `starting_after` (1 endpoint)
 */

export type PaginationStyle = "next" | "cursor" | "page" | "starting_after";

export interface PageInit<T> {
  data: T[];
  hasMore: boolean;
  next: string | null;
  nextCursor: string | null;
  totalResults: number | null;
  found: number | null;
  page: number | null;
  perPage: number | null;
  raw: Record<string, unknown>;
}

/**
 * Typed page container returned by all 40 paginated gigstack API v2 endpoints.
 * Preserves top-level pagination metadata alongside `data`.
 */
export class Page<T = Record<string, unknown>> {
  readonly data: T[];
  readonly hasMore: boolean;
  readonly next: string | null;
  readonly nextCursor: string | null;
  readonly totalResults: number | null;
  readonly found: number | null;
  readonly page: number | null;
  readonly perPage: number | null;
  readonly raw: Record<string, unknown>;

  constructor(init: PageInit<T>) {
    this.data = init.data;
    this.hasMore = init.hasMore;
    this.next = init.next;
    this.nextCursor = init.nextCursor;
    this.totalResults = init.totalResults;
    this.found = init.found;
    this.page = init.page;
    this.perPage = init.perPage;
    this.raw = init.raw;
  }

  /**
   * Build a `Page<T>` from a parsed API v2 list/search JSON payload.
   */
  static fromResponse<T = Record<string, unknown>>(
    body: unknown,
    style: PaginationStyle = "next",
  ): Page<T> {
    const raw: Record<string, unknown> =
      typeof body === "object" && body !== null && !Array.isArray(body)
        ? (body as Record<string, unknown>)
        : { data: Array.isArray(body) ? body : [] };

    const nestedData =
      typeof raw.data === "object" && raw.data !== null && !Array.isArray(raw.data)
        ? (raw.data as Record<string, unknown>)
        : null;

    let items: T[];
    if (Array.isArray(raw.data)) {
      items = raw.data as T[];
    } else if (Array.isArray(raw.items)) {
      items = raw.items as T[];
    } else if (nestedData && Array.isArray(nestedData.items)) {
      items = nestedData.items as T[];
    } else if (nestedData && Array.isArray(nestedData.data)) {
      items = nestedData.data as T[];
    } else {
      items = [];
    }

    const nextVal = raw.next ?? nestedData?.next;
    const nextCursorVal = raw.next_cursor ?? nestedData?.next_cursor;
    const totalResultsVal = raw.total_results ?? nestedData?.total_results;
    const foundVal = raw.found ?? nestedData?.found;
    const pageVal = raw.page ?? nestedData?.page;
    const perPageVal = raw.per_page ?? nestedData?.per_page;
    const hasMoreVal = raw.has_more ?? nestedData?.has_more;

    const next = typeof nextVal === "string" && nextVal.length > 0 ? nextVal : null;
    const nextCursor =
      typeof nextCursorVal === "string" && nextCursorVal.length > 0 ? nextCursorVal : null;
    const totalResults = typeof totalResultsVal === "number" ? totalResultsVal : null;
    const found = typeof foundVal === "number" ? foundVal : null;
    const page = typeof pageVal === "number" ? pageVal : null;
    const perPage = typeof perPageVal === "number" ? perPageVal : null;

    let hasMore: boolean;
    if (typeof hasMoreVal === "boolean") {
      hasMore = hasMoreVal;
    } else if (style === "page") {
      if (found !== null && page !== null && perPage !== null && perPage > 0) {
        hasMore = page * perPage < found;
      } else {
        hasMore = false;
      }
    } else if (style === "cursor") {
      hasMore = nextCursor !== null;
    } else {
      hasMore = next !== null;
    }

    return new Page<T>({
      data: items,
      hasMore,
      next,
      nextCursor,
      totalResults,
      found,
      page,
      perPage,
      raw,
    });
  }
}

export interface AutoPaginator<T> extends AsyncIterable<T> {
  /** Collect all items across pages (optionally capped at `maxItems`). */
  toArray(maxItems?: number): Promise<T[]>;
}

/**
 * Create an `AsyncIterable<T>` that transparently fetches pages across all 4 API v2
 * pagination styles while preserving the caller's original query filters.
 */
export function createAutoPaginator<T, Q extends Record<string, unknown>>(
  style: PaginationStyle,
  initialQuery: Q | undefined,
  fetchPage: (query: Q) => Promise<Page<T>>,
): AutoPaginator<T> {
  async function* generator(): AsyncGenerator<T, void, undefined> {
    const baseQuery: Record<string, unknown> = initialQuery ? { ...initialQuery } : {};
    let currentQuery: Record<string, unknown> = { ...baseQuery };
    let currentPage =
      typeof baseQuery.page === "number" && Number.isFinite(baseQuery.page)
        ? baseQuery.page
        : 1;
    const seenCursors = new Set<string>();

    while (true) {
      const page = await fetchPage(currentQuery as Q);

      for (const item of page.data) {
        yield item;
      }

      if (page.data.length === 0) {
        break;
      }

      if (style === "next") {
        if (!page.hasMore || !page.next || seenCursors.has(page.next)) {
          break;
        }
        seenCursors.add(page.next);
        currentQuery = { ...baseQuery, next: page.next };
      } else if (style === "cursor") {
        if (!page.hasMore || !page.nextCursor || seenCursors.has(page.nextCursor)) {
          break;
        }
        seenCursors.add(page.nextCursor);
        currentQuery = { ...baseQuery, cursor: page.nextCursor };
      } else if (style === "starting_after") {
        if (!page.hasMore || !page.next || seenCursors.has(page.next)) {
          break;
        }
        seenCursors.add(page.next);
        currentQuery = { ...baseQuery, starting_after: page.next };
      } else {
        // style === "page"
        const effectivePage = page.page ?? currentPage;
        const effectivePerPage = page.perPage ?? page.data.length;
        if (page.found !== null && effectivePage * effectivePerPage >= page.found) {
          break;
        }
        if (page.found === null && !page.hasMore) {
          break;
        }
        currentPage = effectivePage + 1;
        currentQuery = { ...baseQuery, page: currentPage };
      }
    }
  }

  return {
    [Symbol.asyncIterator](): AsyncIterator<T> {
      return generator();
    },
    async toArray(maxItems?: number): Promise<T[]> {
      const items: T[] = [];
      for await (const item of generator()) {
        items.push(item);
        if (maxItems !== undefined && items.length >= maxItems) {
          break;
        }
      }
      return items;
    },
  };
}
