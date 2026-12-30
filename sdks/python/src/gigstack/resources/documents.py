from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class DocumentsResource(SyncResource):
    """Synchronous gigstack API v2 Documents resource (8 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List documents (GET /v2/documents)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/documents",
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

        return auto_paging_iter(_fetch, params, "cursor")

    def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create document (POST /v2/documents)."""
        return self._transport.request(
            "POST",
            "/documents",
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
        """Delete document (DELETE /v2/documents/{id})."""
        return self._transport.request(
            "DELETE",
            "/documents/{id}",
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
        """Get document (GET /v2/documents/{id})."""
        return self._transport.request(
            "GET",
            "/documents/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def update(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update document (PATCH /v2/documents/{id})."""
        return self._transport.request(
            "PATCH",
            "/documents/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def analyze(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Analyze document with AI (POST /v2/documents/{id}/analyze)."""
        return self._transport.request(
            "POST",
            "/documents/{id}/analyze",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def unlink(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Unlink document from an entity (DELETE /v2/documents/{id}/link)."""
        return self._transport.request(
            "DELETE",
            "/documents/{id}/link",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def link(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Link document to an entity (POST /v2/documents/{id}/link)."""
        return self._transport.request(
            "POST",
            "/documents/{id}/link",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncDocumentsResource(AsyncResource):
    """Asynchronous gigstack API v2 Documents resource (8 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List documents (GET /v2/documents)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/documents",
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

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create document (POST /v2/documents)."""
        return await self._transport.request(
            "POST",
            "/documents",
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
        """Delete document (DELETE /v2/documents/{id})."""
        return await self._transport.request(
            "DELETE",
            "/documents/{id}",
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
        """Get document (GET /v2/documents/{id})."""
        return await self._transport.request(
            "GET",
            "/documents/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def update(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update document (PATCH /v2/documents/{id})."""
        return await self._transport.request(
            "PATCH",
            "/documents/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def analyze(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Analyze document with AI (POST /v2/documents/{id}/analyze)."""
        return await self._transport.request(
            "POST",
            "/documents/{id}/analyze",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def unlink(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Unlink document from an entity (DELETE /v2/documents/{id}/link)."""
        return await self._transport.request(
            "DELETE",
            "/documents/{id}/link",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def link(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Link document to an entity (POST /v2/documents/{id}/link)."""
        return await self._transport.request(
            "POST",
            "/documents/{id}/link",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
