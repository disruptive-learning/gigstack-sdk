from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import FileInput, coerce_file_upload
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class ClientsResource(SyncResource):
    """Synchronous gigstack API v2 Clients resource (14 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List clients (GET /v2/clients)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/clients",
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
        """Create client (POST /v2/clients)."""
        return self._transport.request(
            "POST",
            "/clients",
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
        """Delete client (DELETE /v2/clients/{id})."""
        return self._transport.request(
            "DELETE",
            "/clients/{id}",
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
        """Get client (GET /v2/clients/{id})."""
        return self._transport.request(
            "GET",
            "/clients/{id}",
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
        """Update client (PUT /v2/clients/{id})."""
        return self._transport.request(
            "PUT",
            "/clients/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def stamp_pending_receipts(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp pending receipts (POST /v2/clients/{id}/stamp-pending-receipts)."""
        return self._transport.request(
            "POST",
            "/clients/{id}/stamp-pending-receipts",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def list_support_documents(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List a client's support documents (GET /v2/clients/{id}/support-documents)."""
        return self._transport.request(
            "GET",
            "/clients/{id}/support-documents",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def upload_support_document(
        self,
        id: str,
        *,
        file: FileInput,
        document_type: str,
        name: str | None = None,
        description: str | None = None,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload a client support document (POST /v2/clients/{id}/support-documents)."""
        return self._transport.request(
            "POST",
            "/clients/{id}/support-documents",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="document.pdf")},
            form_fields={"documentType": document_type, "name": name, "description": description},
            content_type="multipart/form-data",
            options=options,
        )

    def validate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Validate client fiscal information (POST /v2/clients/{id}/validate)."""
        return self._transport.request(
            "POST",
            "/clients/{id}/validate",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def upload_csf(
        self,
        *,
        file: FileInput,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload CSF PDF to create or update client (POST /v2/clients/csf)."""
        return self._transport.request(
            "POST",
            "/clients/csf",
            params=params,
            files={"file": coerce_file_upload(file, default_filename="csf.pdf")},
            content_type="multipart/form-data",
            options=options,
        )

    def create_customer_portal(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get client customer portal access token (POST /v2/clients/customerportal). Deprecated."""
        return self._transport.request(
            "POST",
            "/clients/customerportal",
            params=params,
            body=body,
            options=options,
        )

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/clients/health)."""
        return self._transport.request(
            "GET",
            "/clients/health",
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
        """Search clients (GET /v2/clients/search)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/clients/search",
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

    def validate_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Validate client fiscal information (deprecated path) (POST /v2/clients/validate/{id}). Deprecated."""
        return self._transport.request(
            "POST",
            "/clients/validate/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )


class AsyncClientsResource(AsyncResource):
    """Asynchronous gigstack API v2 Clients resource (14 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List clients (GET /v2/clients)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/clients",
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
        """Create client (POST /v2/clients)."""
        return await self._transport.request(
            "POST",
            "/clients",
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
        """Delete client (DELETE /v2/clients/{id})."""
        return await self._transport.request(
            "DELETE",
            "/clients/{id}",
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
        """Get client (GET /v2/clients/{id})."""
        return await self._transport.request(
            "GET",
            "/clients/{id}",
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
        """Update client (PUT /v2/clients/{id})."""
        return await self._transport.request(
            "PUT",
            "/clients/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def stamp_pending_receipts(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp pending receipts (POST /v2/clients/{id}/stamp-pending-receipts)."""
        return await self._transport.request(
            "POST",
            "/clients/{id}/stamp-pending-receipts",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def list_support_documents(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List a client's support documents (GET /v2/clients/{id}/support-documents)."""
        return await self._transport.request(
            "GET",
            "/clients/{id}/support-documents",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def upload_support_document(
        self,
        id: str,
        *,
        file: FileInput,
        document_type: str,
        name: str | None = None,
        description: str | None = None,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload a client support document (POST /v2/clients/{id}/support-documents)."""
        return await self._transport.request(
            "POST",
            "/clients/{id}/support-documents",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="document.pdf")},
            form_fields={"documentType": document_type, "name": name, "description": description},
            content_type="multipart/form-data",
            options=options,
        )

    async def validate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Validate client fiscal information (POST /v2/clients/{id}/validate)."""
        return await self._transport.request(
            "POST",
            "/clients/{id}/validate",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def upload_csf(
        self,
        *,
        file: FileInput,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload CSF PDF to create or update client (POST /v2/clients/csf)."""
        return await self._transport.request(
            "POST",
            "/clients/csf",
            params=params,
            files={"file": coerce_file_upload(file, default_filename="csf.pdf")},
            content_type="multipart/form-data",
            options=options,
        )

    async def create_customer_portal(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get client customer portal access token (POST /v2/clients/customerportal). Deprecated."""
        return await self._transport.request(
            "POST",
            "/clients/customerportal",
            params=params,
            body=body,
            options=options,
        )

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/clients/health)."""
        return await self._transport.request(
            "GET",
            "/clients/health",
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
        """Search clients (GET /v2/clients/search)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/clients/search",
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

    async def validate_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Validate client fiscal information (deprecated path) (POST /v2/clients/validate/{id}). Deprecated."""
        return await self._transport.request(
            "POST",
            "/clients/validate/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )
