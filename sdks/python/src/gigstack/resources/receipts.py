from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class ReceiptsResource(SyncResource):
    """Synchronous gigstack API v2 Receipts resource (10 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List receipts (GET /v2/receipts)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/receipts",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create receipt (POST /v2/receipts)."""
        return self._transport.request(
            "POST",
            "/receipts",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel receipt (deprecated DELETE) (DELETE /v2/receipts/{id}). Deprecated."""
        return self._transport.request(
            "DELETE",
            "/receipts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get receipt (GET /v2/receipts/{id})."""
        return self._transport.request(
            "GET",
            "/receipts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def cancel(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel receipt (POST /v2/receipts/{id}/cancel)."""
        return self._transport.request(
            "POST",
            "/receipts/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def reopen(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reopen receipt (POST /v2/receipts/{id}/reopen)."""
        return self._transport.request(
            "POST",
            "/receipts/{id}/reopen",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def stamp(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp receipt (POST /v2/receipts/{id}/stamp)."""
        return self._transport.request(
            "POST",
            "/receipts/{id}/stamp",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def create_from_payments(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create receipts for paid payments (POST /v2/receipts/from-payments)."""
        return self._transport.request(
            "POST",
            "/receipts/from-payments",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/receipts/health)."""
        return self._transport.request(
            "GET",
            "/receipts/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    def search(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search receipts (GET /v2/receipts/search)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/receipts/search",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def search_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from search()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.search(page_params, options=options)

        return auto_paging_iter(_fetch, params, "page")


class AsyncReceiptsResource(AsyncResource):
    """Asynchronous gigstack API v2 Receipts resource (10 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List receipts (GET /v2/receipts)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/receipts",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create receipt (POST /v2/receipts)."""
        return await self._transport.request(
            "POST",
            "/receipts",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel receipt (deprecated DELETE) (DELETE /v2/receipts/{id}). Deprecated."""
        return await self._transport.request(
            "DELETE",
            "/receipts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get receipt (GET /v2/receipts/{id})."""
        return await self._transport.request(
            "GET",
            "/receipts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def cancel(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel receipt (POST /v2/receipts/{id}/cancel)."""
        return await self._transport.request(
            "POST",
            "/receipts/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def reopen(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reopen receipt (POST /v2/receipts/{id}/reopen)."""
        return await self._transport.request(
            "POST",
            "/receipts/{id}/reopen",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def stamp(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp receipt (POST /v2/receipts/{id}/stamp)."""
        return await self._transport.request(
            "POST",
            "/receipts/{id}/stamp",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def create_from_payments(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create receipts for paid payments (POST /v2/receipts/from-payments)."""
        return await self._transport.request(
            "POST",
            "/receipts/from-payments",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/receipts/health)."""
        return await self._transport.request(
            "GET",
            "/receipts/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    async def search(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search receipts (GET /v2/receipts/search)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/receipts/search",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def search_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from search()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.search(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "page")
