from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import BinaryFile, extract_binary_file
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class PayrollResource(SyncResource):
    """Synchronous gigstack API v2 Payroll resource (5 endpoints)."""

    def list_receipts(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List payroll receipts (GET /v2/payroll/receipts)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/payroll/receipts",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_receipts_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_receipts()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_receipts(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create_receipt(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp payroll receipt (POST /v2/payroll/receipts)."""
        return self._transport.request(
            "POST",
            "/payroll/receipts",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_receipt(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payroll receipt (GET /v2/payroll/receipts/{id})."""
        return self._transport.request(
            "GET",
            "/payroll/receipts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def get_receipt_files(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payroll receipt XML (GET /v2/payroll/receipts/{id}/files)."""
        return self._transport.request(
            "GET",
            "/payroll/receipts/{id}/files",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def calculate_receipt(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Calculate payroll receipt (POST /v2/payroll/receipts/calculate)."""
        return self._transport.request(
            "POST",
            "/payroll/receipts/calculate",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def download_xml(
        self,
        id: str,
        *,
        raw: bool = True,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a payroll receipt XML as binary bytes (supports raw XML or base64 JSON)."""
        query = dict(params) if params else {}
        query["type"] = "xml"
        if raw:
            query["format"] = "raw"
        response = self._transport.request(
            "GET",
            "/payroll/receipts/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
            raw_envelope=True,
        )
        payload = (
            response.data.get("data", response.data)
            if isinstance(response.data, Mapping)
            else response.data
        )
        return extract_binary_file(
            payload,
            preferred_type="xml",
            default_filename=f"{id}.xml",
            default_content_type="application/xml",
            headers=response.headers,
        )


class AsyncPayrollResource(AsyncResource):
    """Asynchronous gigstack API v2 Payroll resource (5 endpoints)."""

    async def list_receipts(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List payroll receipts (GET /v2/payroll/receipts)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/payroll/receipts",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_receipts_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_receipts()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_receipts(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create_receipt(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp payroll receipt (POST /v2/payroll/receipts)."""
        return await self._transport.request(
            "POST",
            "/payroll/receipts",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_receipt(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payroll receipt (GET /v2/payroll/receipts/{id})."""
        return await self._transport.request(
            "GET",
            "/payroll/receipts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def get_receipt_files(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payroll receipt XML (GET /v2/payroll/receipts/{id}/files)."""
        return await self._transport.request(
            "GET",
            "/payroll/receipts/{id}/files",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def calculate_receipt(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Calculate payroll receipt (POST /v2/payroll/receipts/calculate)."""
        return await self._transport.request(
            "POST",
            "/payroll/receipts/calculate",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def download_xml(
        self,
        id: str,
        *,
        raw: bool = True,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a payroll receipt XML as binary bytes (supports raw XML or base64 JSON)."""
        query = dict(params) if params else {}
        query["type"] = "xml"
        if raw:
            query["format"] = "raw"
        response = await self._transport.request(
            "GET",
            "/payroll/receipts/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
            raw_envelope=True,
        )
        payload = (
            response.data.get("data", response.data)
            if isinstance(response.data, Mapping)
            else response.data
        )
        return extract_binary_file(
            payload,
            preferred_type="xml",
            default_filename=f"{id}.xml",
            default_content_type="application/xml",
            headers=response.headers,
        )
