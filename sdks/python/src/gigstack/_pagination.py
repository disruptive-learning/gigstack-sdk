from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Iterator, Mapping
from dataclasses import dataclass, field
from typing import Any, Callable, Generic, Literal, TypeVar

T = TypeVar("T")

PaginationStyle = Literal["next", "cursor", "page", "starting_after"]

_KNOWN_PAGE_KEYS = frozenset(
    {
        "success",
        "message",
        "timestamp",
        "data",
        "items",
        "has_more",
        "next",
        "next_cursor",
        "total_results",
        "found",
        "page",
        "per_page",
    }
)


@dataclass
class Page(Generic[T]):
    """Paginated API v2 response preserving top-level metadata across all 4 pagination styles."""

    data: list[T]
    has_more: bool = False
    next: str | None = None
    next_cursor: str | None = None
    total_results: int | None = None
    found: int | None = None
    page: int | None = None
    per_page: int | None = None
    extra: dict[str, Any] = field(default_factory=dict)

    def __iter__(self) -> Iterator[T]:
        return iter(self.data)

    def __len__(self) -> int:
        return len(self.data)

    @classmethod
    def from_response(cls, body: Any) -> Page[Any]:
        """Build a Page from any API v2 list/search response envelope."""
        if body is None:
            return cls(data=[])
        if isinstance(body, list):
            return cls(data=list(body))
        if not isinstance(body, Mapping):
            return cls(data=[body])

        # Some cursor endpoints wrap { items, next_cursor } or { data, has_more, next_cursor }
        # inside a top-level `data` object; merge inner metadata without losing top-level fields.
        raw_data = body.get("data")
        source: Mapping[str, Any] = body
        extra: dict[str, Any] = {k: v for k, v in body.items() if k not in _KNOWN_PAGE_KEYS}

        if isinstance(raw_data, list):
            items: list[Any] = list(raw_data)
        elif isinstance(raw_data, Mapping):
            source = raw_data
            for k, v in raw_data.items():
                if k not in _KNOWN_PAGE_KEYS and k not in extra:
                    extra[k] = v
            nested_items = raw_data.get("data")
            if isinstance(nested_items, list):
                items = list(nested_items)
            elif isinstance(raw_data.get("items"), list):
                items = list(raw_data["items"])
            else:
                items = []
        elif isinstance(body.get("items"), list):
            items = list(body["items"])
        else:
            items = []

        def _pick(key: str) -> Any:
            if key in body and body[key] is not None:
                return body[key]
            return source.get(key)

        has_more_raw = _pick("has_more")
        next_val = _pick("next")
        next_cursor_val = _pick("next_cursor")
        total_results_val = _pick("total_results")
        found_val = _pick("found")
        page_val = _pick("page")
        per_page_val = _pick("per_page")

        page_int = int(page_val) if isinstance(page_val, int) else None
        per_page_int = int(per_page_val) if isinstance(per_page_val, int) else None
        found_int = int(found_val) if isinstance(found_val, int) else None

        if isinstance(has_more_raw, bool):
            has_more = has_more_raw
        elif found_int is not None and page_int is not None and per_page_int is not None:
            has_more = (page_int * per_page_int) < found_int
        else:
            has_more = bool(next_val or next_cursor_val)

        return cls(
            data=items,
            has_more=has_more,
            next=str(next_val) if next_val is not None else None,
            next_cursor=str(next_cursor_val) if next_cursor_val is not None else None,
            total_results=int(total_results_val) if isinstance(total_results_val, int) else None,
            found=found_int,
            page=page_int,
            per_page=per_page_int,
            extra=extra,
        )


def _next_page_params(
    current: Page[Any],
    params: dict[str, Any],
    style: PaginationStyle,
) -> dict[str, Any] | None:
    """Compute query parameters for the next page, or return None when pagination is exhausted."""
    if not current.data:
        return None

    updated = dict(params)
    if style == "next":
        token = current.next
        if not current.has_more or not token or params.get("next") == token:
            return None
        updated["next"] = token
        return updated

    if style == "cursor":
        token = current.next_cursor
        if not current.has_more or not token or params.get("cursor") == token:
            return None
        updated["cursor"] = token
        return updated

    if style == "starting_after":
        token = current.next
        if not current.has_more or not token or params.get("starting_after") == token:
            return None
        updated["starting_after"] = token
        return updated

    # style == "page"
    current_page = current.page if current.page is not None else int(params.get("page", 1))
    per_page = (
        current.per_page
        if current.per_page is not None
        else int(params.get("limit", len(current.data)))
    )
    if current.found is not None:
        if current_page * per_page >= current.found:
            return None
    elif not current.has_more:
        return None
    updated["page"] = current_page + 1
    return updated


def auto_paging_iter(
    fetch_page: Callable[[dict[str, Any]], Page[T]],
    initial_params: Mapping[str, Any] | None,
    style: PaginationStyle,
) -> Iterator[T]:
    """Synchronously iterate through all items across pages, preserving original filters."""
    params: dict[str, Any] = dict(initial_params) if initial_params else {}
    while True:
        page = fetch_page(params)
        yield from page.data
        next_params = _next_page_params(page, params, style)
        if next_params is None:
            break
        params = next_params


async def async_auto_paging_iter(
    fetch_page: Callable[[dict[str, Any]], Awaitable[Page[T]]],
    initial_params: Mapping[str, Any] | None,
    style: PaginationStyle,
) -> AsyncIterator[T]:
    """Asynchronously iterate through all items across pages, preserving original filters."""
    params: dict[str, Any] = dict(initial_params) if initial_params else {}
    while True:
        page = await fetch_page(params)
        for item in page.data:
            yield item
        next_params = _next_page_params(page, params, style)
        if next_params is None:
            break
        params = next_params
