from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import BinaryFile, extract_binary_file
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class RetentionsResource(SyncResource):
    """Synchronous gigstack API v2 Retentions resource (6 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List retentions (GET /v2/retentions)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/retentions",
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
        """Create retention (POST /v2/retentions)."""
        return self._transport.request(
            "POST",
            "/retentions",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel retention (deprecated DELETE) (DELETE /v2/retentions/{id}). Deprecated."""
        return self._transport.request(
            "DELETE",
            "/retentions/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get retention (GET /v2/retentions/{id})."""
        return self._transport.request(
            "GET",
            "/retentions/{id}",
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
        """Cancel retention (POST /v2/retentions/{id}/cancel)."""
        return self._transport.request(
            "POST",
            "/retentions/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_files(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get retention files (GET /v2/retentions/{id}/files)."""
        return self._transport.request(
            "GET",
            "/retentions/{id}/files",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def download_pdf(
        self,
        id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a retention PDF as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "pdf"
        raw = self._transport.request(
            "GET",
            "/retentions/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
            raw_envelope=True,
        )
        payload = raw.data.get("data", raw.data) if isinstance(raw.data, Mapping) else raw.data
        return extract_binary_file(
            payload,
            preferred_type="pdf",
            default_filename=f"{id}.pdf",
            default_content_type="application/pdf",
            headers=raw.headers,
        )

    def download_xml(
        self,
        id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a retention XML as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "xml"
        raw = self._transport.request(
            "GET",
            "/retentions/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
            raw_envelope=True,
        )
        payload = raw.data.get("data", raw.data) if isinstance(raw.data, Mapping) else raw.data
        return extract_binary_file(
            payload,
            preferred_type="xml",
            default_filename=f"{id}.xml",
            default_content_type="application/xml",
            headers=raw.headers,
        )


class AsyncRetentionsResource(AsyncResource):
    """Asynchronous gigstack API v2 Retentions resource (6 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List retentions (GET /v2/retentions)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/retentions",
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
        """Create retention (POST /v2/retentions)."""
        return await self._transport.request(
            "POST",
            "/retentions",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel retention (deprecated DELETE) (DELETE /v2/retentions/{id}). Deprecated."""
        return await self._transport.request(
            "DELETE",
            "/retentions/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get retention (GET /v2/retentions/{id})."""
        return await self._transport.request(
            "GET",
            "/retentions/{id}",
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
        """Cancel retention (POST /v2/retentions/{id}/cancel)."""
        return await self._transport.request(
            "POST",
            "/retentions/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_files(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get retention files (GET /v2/retentions/{id}/files)."""
        return await self._transport.request(
            "GET",
            "/retentions/{id}/files",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def download_pdf(
        self,
        id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a retention PDF as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "pdf"
        raw = await self._transport.request(
            "GET",
            "/retentions/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
            raw_envelope=True,
        )
        payload = raw.data.get("data", raw.data) if isinstance(raw.data, Mapping) else raw.data
        return extract_binary_file(
            payload,
            preferred_type="pdf",
            default_filename=f"{id}.pdf",
            default_content_type="application/pdf",
            headers=raw.headers,
        )

    async def download_xml(
        self,
        id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a retention XML as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "xml"
        raw = await self._transport.request(
            "GET",
            "/retentions/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
            raw_envelope=True,
        )
        payload = raw.data.get("data", raw.data) if isinstance(raw.data, Mapping) else raw.data
        return extract_binary_file(
            payload,
            preferred_type="xml",
            default_filename=f"{id}.xml",
            default_content_type="application/xml",
            headers=raw.headers,
        )
