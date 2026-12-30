from __future__ import annotations

import httpx

from gigstack import AsyncGigstack, Gigstack, Page


def test_sync_next_style_pagination_preserves_filters_and_metadata() -> None:
    seen_queries: list[dict[str, str]] = []

    def handler(req: httpx.Request) -> httpx.Response:
        q = dict(req.url.params)
        seen_queries.append(q)
        if "next" not in q:
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": [{"id": "cli_1"}, {"id": "cli_2"}],
                    "next": "tok_2",
                    "has_more": True,
                    "total_results": 3,
                    "livemode": False,
                },
            )
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": "cli_3"}],
                "next": None,
                "has_more": False,
                "total_results": 3,
            },
        )

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        first_page = client.clients.list({"limit": 2, "created[gte]": "1700000000"})
        assert isinstance(first_page, Page)
        assert len(first_page) == 2
        assert first_page.has_more is True
        assert first_page.next == "tok_2"
        assert first_page.total_results == 3
        assert first_page.extra["livemode"] is False

        seen_queries.clear()
        items = list(client.clients.list_auto_paging({"limit": 2, "created[gte]": "1700000000"}))
        assert [i["id"] for i in items] == ["cli_1", "cli_2", "cli_3"]
        assert len(seen_queries) == 2
        assert seen_queries[0]["created[gte]"] == "1700000000"
        assert seen_queries[1]["created[gte]"] == "1700000000"
        assert seen_queries[1]["next"] == "tok_2"


def test_sync_cursor_style_pagination_and_nested_items() -> None:
    seen_queries: list[dict[str, str]] = []

    def handler(req: httpx.Request) -> httpx.Response:
        q = dict(req.url.params)
        seen_queries.append(q)
        if q.get("cursor") is None:
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": {
                        "items": [{"id": "key_1"}],
                        "next_cursor": "cur_2",
                        "capabilities": {"can_create": True},
                    },
                },
            )
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": {"items": [{"id": "key_2"}], "next_cursor": None},
            },
        )

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        items = list(
            client.api_keys.list_scoped_auto_paging({"billing_account_id": "ba_1", "limit": 1})
        )
        assert [i["id"] for i in items] == ["key_1", "key_2"]
        assert seen_queries[1]["cursor"] == "cur_2"
        assert seen_queries[1]["billing_account_id"] == "ba_1"


def test_sync_page_style_pagination() -> None:
    seen_pages: list[str | None] = []

    def handler(req: httpx.Request) -> httpx.Response:
        p = req.url.params.get("page")
        seen_pages.append(p)
        if p in (None, "1"):
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": [{"id": "c1"}, {"id": "c2"}],
                    "found": 3,
                    "page": 1,
                    "per_page": 2,
                },
            )
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": "c3"}],
                "found": 3,
                "page": 2,
                "per_page": 2,
            },
        )

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        # Verify has_more inference on list_page responses without explicit has_more key
        page1 = client.clients.search({"q": "acme", "limit": 2, "page": 1})
        assert page1.has_more is True
        assert page1.found == 3
        page2 = client.clients.search({"q": "acme", "limit": 2, "page": 2})
        assert page2.has_more is False

        seen_pages.clear()
        items = list(client.clients.search_auto_paging({"q": "acme", "limit": 2}))
        assert [i["id"] for i in items] == ["c1", "c2", "c3"]
        assert seen_pages == [None, "2"]


def test_page_style_stops_when_found_missing_and_has_more_false() -> None:
    calls = 0

    def handler(req: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(200, json={"success": True, "data": [{"id": "only_1"}], "page": 1, "per_page": 1})

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        items = list(client.clients.search_auto_paging({"q": "single"}))
        assert [i["id"] for i in items] == ["only_1"]
        assert calls == 1


def test_sync_starting_after_style_pagination() -> None:
    seen_after: list[str | None] = []

    def handler(req: httpx.Request) -> httpx.Response:
        sa = req.url.params.get("starting_after")
        seen_after.append(sa)
        if sa is None:
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": [{"uuid": "u1"}],
                    "has_more": True,
                    "next": "u1",
                },
            )
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"uuid": "u2"}],
                "has_more": False,
                "next": None,
            },
        )

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        items = list(client.sat_bulk_download.list_sat_invoices_auto_paging({"limit": 1}))
        assert [i["uuid"] for i in items] == ["u1", "u2"]
        assert seen_after == [None, "u1"]


async def test_async_all_four_pagination_styles() -> None:
    def handler(req: httpx.Request) -> httpx.Response:
        path = req.url.path
        q = req.url.params
        if path.endswith("/clients"):
            if "next" not in q:
                return httpx.Response(200, json={"data": [{"id": "n1"}], "has_more": True, "next": "n_tok"})
            return httpx.Response(200, json={"data": [{"id": "n2"}], "has_more": False, "next": None})
        if path.endswith("/webhooks"):
            if "cursor" not in q:
                return httpx.Response(200, json={"data": [{"id": "w1"}], "has_more": True, "next_cursor": "c_tok"})
            return httpx.Response(200, json={"data": [{"id": "w2"}], "has_more": False, "next_cursor": None})
        if path.endswith("/clients/search"):
            if q.get("page") in (None, "1"):
                return httpx.Response(200, json={"data": [{"id": "p1"}], "found": 2, "page": 1, "per_page": 1})
            return httpx.Response(200, json={"data": [{"id": "p2"}], "found": 2, "page": 2, "per_page": 1})
        if path.endswith("/invoices/sat"):
            if "starting_after" not in q:
                return httpx.Response(200, json={"data": [{"id": "s1"}], "has_more": True, "next": "s1"})
            return httpx.Response(200, json={"data": [{"id": "s2"}], "has_more": False, "next": None})
        raise AssertionError(f"Unexpected path {path}")

    http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    async with AsyncGigstack(api_key="test", http_client=http) as client:
        assert [x["id"] async for x in client.clients.list_auto_paging()] == ["n1", "n2"]
        assert [x["id"] async for x in client.webhooks.list_auto_paging()] == ["w1", "w2"]
        assert [x["id"] async for x in client.clients.search_auto_paging({"q": "x"})] == ["p1", "p2"]
        assert [x["id"] async for x in client.sat_bulk_download.list_sat_invoices_auto_paging()] == ["s1", "s2"]
