from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import BinaryFile, FileInput, coerce_file_upload, extract_binary_file
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class SatBulkDownloadResource(SyncResource):
    """Synchronous gigstack API v2 SAT bulk download resource (30 endpoints)."""

    def activate(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Activate Descarga Masiva SAT (POST /v2/invoices/download/activate)."""
        return self._transport.request(
            "POST",
            "/invoices/download/activate",
            params=params,
            body=body,
            options=options,
        )

    def get_activation_status(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Check activation status (GET /v2/invoices/download/activate/status)."""
        return self._transport.request(
            "GET",
            "/invoices/download/activate/status",
            params=params,
            options=options,
        )

    def delete_ciec(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect the CIEC (DELETE /v2/invoices/download/ciec)."""
        return self._transport.request(
            "DELETE",
            "/invoices/download/ciec",
            params=params,
            options=options,
        )

    def get_ciec(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get the CIEC connection status (GET /v2/invoices/download/ciec)."""
        return self._transport.request(
            "GET",
            "/invoices/download/ciec",
            params=params,
            options=options,
        )

    def connect_ciec(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Connect with the SAT password (CIEC) (POST /v2/invoices/download/ciec)."""
        return self._transport.request(
            "POST",
            "/invoices/download/ciec",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def deactivate(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Deactivate Descarga Masiva SAT (POST /v2/invoices/download/deactivate)."""
        return self._transport.request(
            "POST",
            "/invoices/download/deactivate",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    def get_debug(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Debug registration status (GET /v2/invoices/download/debug)."""
        return self._transport.request(
            "GET",
            "/invoices/download/debug",
            params=params,
            options=options,
        )

    def enable_sync(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Enable SAT sync (POST /v2/invoices/download/enable-sync)."""
        return self._transport.request(
            "POST",
            "/invoices/download/enable-sync",
            params=params,
            body=body,
            options=options,
        )

    def upload_fiel(
        self,
        *,
        cert: FileInput,
        key: FileInput,
        password: str,
        sync_period: str | None = None,
        phone: str | None = None,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload FIEL credentials (POST /v2/invoices/download/fiel)."""
        return self._transport.request(
            "POST",
            "/invoices/download/fiel",
            params=params,
            files={"cert": coerce_file_upload(cert, default_filename="cert.cer"), "key": coerce_file_upload(key, default_filename="key.key")},
            form_fields={"password": password, "sync_period": sync_period, "phone": phone},
            content_type="multipart/form-data",
            options=options,
        )

    def import_invoices(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Download XMLs for chosen CFDIs (POST /v2/invoices/download/import)."""
        return self._transport.request(
            "POST",
            "/invoices/download/import",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_downloaded_invoice(
        self,
        uuid: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get single invoice from SAT (GET /v2/invoices/download/invoice/{uuid})."""
        return self._transport.request(
            "GET",
            "/invoices/download/invoice/{uuid}",
            path_params={"uuid": uuid},
            params=params,
            options=options,
        )

    def list_jobs(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List recent preview and import jobs (GET /v2/invoices/download/jobs)."""
        return self._transport.request(
            "GET",
            "/invoices/download/jobs",
            params=params,
            options=options,
        )

    def retrieve_job(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get one job with per-window detail (GET /v2/invoices/download/jobs/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/download/jobs/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def cancel_job(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stop a running job (POST /v2/invoices/download/jobs/{id}/cancel)."""
        return self._transport.request(
            "POST",
            "/invoices/download/jobs/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def retrieve_package(
        self,
        package_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Download XML package (GET /v2/invoices/download/package/{package_id})."""
        return self._transport.request(
            "GET",
            "/invoices/download/package/{package_id}",
            path_params={"package_id": package_id},
            params=params,
            options=options,
        )

    def connect_fiel_pfx(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Connect FIEL credentials from a PFX file (POST /v2/invoices/download/pfx)."""
        return self._transport.request(
            "POST",
            "/invoices/download/pfx",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def create_preview(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Preview a range of SAT history before paying for it (POST /v2/invoices/download/preview)."""
        return self._transport.request(
            "POST",
            "/invoices/download/preview",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_progress(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get SAT history sync progress (GET /v2/invoices/download/progress)."""
        return self._transport.request(
            "GET",
            "/invoices/download/progress",
            params=params,
            options=options,
        )

    def register(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register business with SAT (manual) (POST /v2/invoices/download/register)."""
        return self._transport.request(
            "POST",
            "/invoices/download/register",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def create_request(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create bulk download request (POST /v2/invoices/download/request)."""
        return self._transport.request(
            "POST",
            "/invoices/download/request",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_schedule(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get schedule configuration (GET /v2/invoices/download/schedule)."""
        return self._transport.request(
            "GET",
            "/invoices/download/schedule",
            params=params,
            options=options,
        )

    def update_schedule(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Save schedule configuration (PUT /v2/invoices/download/schedule)."""
        return self._transport.request(
            "PUT",
            "/invoices/download/schedule",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_schedule_history(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get download request history (GET /v2/invoices/download/schedule/history)."""
        return self._transport.request(
            "GET",
            "/invoices/download/schedule/history",
            params=params,
            options=options,
        )

    def get_request_status(
        self,
        request_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Check download request status (GET /v2/invoices/download/status/{request_id})."""
        return self._transport.request(
            "GET",
            "/invoices/download/status/{request_id}",
            path_params={"request_id": request_id},
            params=params,
            options=options,
        )

    def update_sync_period(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update bulk-download sync period (PUT /v2/invoices/download/sync-period)."""
        return self._transport.request(
            "PUT",
            "/invoices/download/sync-period",
            params=params,
            body=body,
            options=options,
        )

    def import_xml(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Import CFDI XMLs the team already holds (POST /v2/invoices/import)."""
        return self._transport.request(
            "POST",
            "/invoices/import",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_sat_invoices(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List SAT invoices (GET /v2/invoices/sat)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/sat",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_sat_invoices_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_sat_invoices()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_sat_invoices(page_params, options=options)

        return auto_paging_iter(_fetch, params, "starting_after")

    def retrieve_sat_invoice(
        self,
        uuid: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a SAT invoice (GET /v2/invoices/sat/{uuid})."""
        return self._transport.request(
            "GET",
            "/invoices/sat/{uuid}",
            path_params={"uuid": uuid},
            params=params,
            options=options,
        )

    def generate_sat_pdf(
        self,
        uuid: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Generate PDF for a received SAT invoice (POST /v2/invoices/sat/{uuid}/pdf)."""
        return self._transport.request(
            "POST",
            "/invoices/sat/{uuid}/pdf",
            path_params={"uuid": uuid},
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    def retry_sat_xml(
        self,
        uuid: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retry XML download (POST /v2/invoices/sat/{uuid}/retry-xml)."""
        return self._transport.request(
            "POST",
            "/invoices/sat/{uuid}/retry-xml",
            path_params={"uuid": uuid},
            params=params,
            body=body,
            options=options,
        )

    def download_package_zip(
        self,
        package_id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a SAT bulk download package ZIP as decoded binary bytes."""
        raw = self._transport.request(
            "GET",
            "/invoices/download/package/{package_id}",
            path_params={"package_id": package_id},
            params=params,
            options=options,
            raw_envelope=True,
        )
        payload = raw.data.get("data", raw.data) if isinstance(raw.data, Mapping) else raw.data
        return extract_binary_file(
            payload,
            preferred_type="zip",
            default_filename=f"{package_id}.zip",
            default_content_type="application/zip",
            headers=raw.headers,
        )

    def download_sat_pdf(
        self,
        uuid: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Generate and decode a PDF for a synced SAT CFDI UUID."""
        raw = self._transport.request(
            "POST",
            "/invoices/sat/{uuid}/pdf",
            path_params={"uuid": uuid},
            params=params,
            unwrap_mode="raw",
            options=options,
            raw_envelope=True,
        )
        return extract_binary_file(
            raw.data,
            preferred_type="pdf",
            default_filename=f"{uuid}.pdf",
            default_content_type="application/pdf",
            headers=raw.headers,
        )


class AsyncSatBulkDownloadResource(AsyncResource):
    """Asynchronous gigstack API v2 SAT bulk download resource (30 endpoints)."""

    async def activate(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Activate Descarga Masiva SAT (POST /v2/invoices/download/activate)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/activate",
            params=params,
            body=body,
            options=options,
        )

    async def get_activation_status(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Check activation status (GET /v2/invoices/download/activate/status)."""
        return await self._transport.request(
            "GET",
            "/invoices/download/activate/status",
            params=params,
            options=options,
        )

    async def delete_ciec(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect the CIEC (DELETE /v2/invoices/download/ciec)."""
        return await self._transport.request(
            "DELETE",
            "/invoices/download/ciec",
            params=params,
            options=options,
        )

    async def get_ciec(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get the CIEC connection status (GET /v2/invoices/download/ciec)."""
        return await self._transport.request(
            "GET",
            "/invoices/download/ciec",
            params=params,
            options=options,
        )

    async def connect_ciec(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Connect with the SAT password (CIEC) (POST /v2/invoices/download/ciec)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/ciec",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def deactivate(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Deactivate Descarga Masiva SAT (POST /v2/invoices/download/deactivate)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/deactivate",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    async def get_debug(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Debug registration status (GET /v2/invoices/download/debug)."""
        return await self._transport.request(
            "GET",
            "/invoices/download/debug",
            params=params,
            options=options,
        )

    async def enable_sync(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Enable SAT sync (POST /v2/invoices/download/enable-sync)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/enable-sync",
            params=params,
            body=body,
            options=options,
        )

    async def upload_fiel(
        self,
        *,
        cert: FileInput,
        key: FileInput,
        password: str,
        sync_period: str | None = None,
        phone: str | None = None,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload FIEL credentials (POST /v2/invoices/download/fiel)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/fiel",
            params=params,
            files={"cert": coerce_file_upload(cert, default_filename="cert.cer"), "key": coerce_file_upload(key, default_filename="key.key")},
            form_fields={"password": password, "sync_period": sync_period, "phone": phone},
            content_type="multipart/form-data",
            options=options,
        )

    async def import_invoices(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Download XMLs for chosen CFDIs (POST /v2/invoices/download/import)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/import",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_downloaded_invoice(
        self,
        uuid: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get single invoice from SAT (GET /v2/invoices/download/invoice/{uuid})."""
        return await self._transport.request(
            "GET",
            "/invoices/download/invoice/{uuid}",
            path_params={"uuid": uuid},
            params=params,
            options=options,
        )

    async def list_jobs(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List recent preview and import jobs (GET /v2/invoices/download/jobs)."""
        return await self._transport.request(
            "GET",
            "/invoices/download/jobs",
            params=params,
            options=options,
        )

    async def retrieve_job(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get one job with per-window detail (GET /v2/invoices/download/jobs/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/download/jobs/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def cancel_job(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stop a running job (POST /v2/invoices/download/jobs/{id}/cancel)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/jobs/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def retrieve_package(
        self,
        package_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Download XML package (GET /v2/invoices/download/package/{package_id})."""
        return await self._transport.request(
            "GET",
            "/invoices/download/package/{package_id}",
            path_params={"package_id": package_id},
            params=params,
            options=options,
        )

    async def connect_fiel_pfx(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Connect FIEL credentials from a PFX file (POST /v2/invoices/download/pfx)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/pfx",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def create_preview(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Preview a range of SAT history before paying for it (POST /v2/invoices/download/preview)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/preview",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_progress(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get SAT history sync progress (GET /v2/invoices/download/progress)."""
        return await self._transport.request(
            "GET",
            "/invoices/download/progress",
            params=params,
            options=options,
        )

    async def register(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register business with SAT (manual) (POST /v2/invoices/download/register)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/register",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def create_request(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create bulk download request (POST /v2/invoices/download/request)."""
        return await self._transport.request(
            "POST",
            "/invoices/download/request",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_schedule(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get schedule configuration (GET /v2/invoices/download/schedule)."""
        return await self._transport.request(
            "GET",
            "/invoices/download/schedule",
            params=params,
            options=options,
        )

    async def update_schedule(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Save schedule configuration (PUT /v2/invoices/download/schedule)."""
        return await self._transport.request(
            "PUT",
            "/invoices/download/schedule",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_schedule_history(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get download request history (GET /v2/invoices/download/schedule/history)."""
        return await self._transport.request(
            "GET",
            "/invoices/download/schedule/history",
            params=params,
            options=options,
        )

    async def get_request_status(
        self,
        request_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Check download request status (GET /v2/invoices/download/status/{request_id})."""
        return await self._transport.request(
            "GET",
            "/invoices/download/status/{request_id}",
            path_params={"request_id": request_id},
            params=params,
            options=options,
        )

    async def update_sync_period(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update bulk-download sync period (PUT /v2/invoices/download/sync-period)."""
        return await self._transport.request(
            "PUT",
            "/invoices/download/sync-period",
            params=params,
            body=body,
            options=options,
        )

    async def import_xml(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Import CFDI XMLs the team already holds (POST /v2/invoices/import)."""
        return await self._transport.request(
            "POST",
            "/invoices/import",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_sat_invoices(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List SAT invoices (GET /v2/invoices/sat)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/sat",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_sat_invoices_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_sat_invoices()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_sat_invoices(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "starting_after")

    async def retrieve_sat_invoice(
        self,
        uuid: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a SAT invoice (GET /v2/invoices/sat/{uuid})."""
        return await self._transport.request(
            "GET",
            "/invoices/sat/{uuid}",
            path_params={"uuid": uuid},
            params=params,
            options=options,
        )

    async def generate_sat_pdf(
        self,
        uuid: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Generate PDF for a received SAT invoice (POST /v2/invoices/sat/{uuid}/pdf)."""
        return await self._transport.request(
            "POST",
            "/invoices/sat/{uuid}/pdf",
            path_params={"uuid": uuid},
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    async def retry_sat_xml(
        self,
        uuid: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retry XML download (POST /v2/invoices/sat/{uuid}/retry-xml)."""
        return await self._transport.request(
            "POST",
            "/invoices/sat/{uuid}/retry-xml",
            path_params={"uuid": uuid},
            params=params,
            body=body,
            options=options,
        )

    async def download_package_zip(
        self,
        package_id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Download a SAT bulk download package ZIP as decoded binary bytes."""
        raw = await self._transport.request(
            "GET",
            "/invoices/download/package/{package_id}",
            path_params={"package_id": package_id},
            params=params,
            options=options,
            raw_envelope=True,
        )
        payload = raw.data.get("data", raw.data) if isinstance(raw.data, Mapping) else raw.data
        return extract_binary_file(
            payload,
            preferred_type="zip",
            default_filename=f"{package_id}.zip",
            default_content_type="application/zip",
            headers=raw.headers,
        )

    async def download_sat_pdf(
        self,
        uuid: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> BinaryFile:
        """Generate and decode a PDF for a synced SAT CFDI UUID."""
        raw = await self._transport.request(
            "POST",
            "/invoices/sat/{uuid}/pdf",
            path_params={"uuid": uuid},
            params=params,
            unwrap_mode="raw",
            options=options,
            raw_envelope=True,
        )
        return extract_binary_file(
            raw.data,
            preferred_type="pdf",
            default_filename=f"{uuid}.pdf",
            default_content_type="application/pdf",
            headers=raw.headers,
        )
