from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import BinaryFile, FileInput, coerce_file_upload, extract_binary_file
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class InvoicesResource(SyncResource):
    """Synchronous gigstack API v2 Invoices resource (35 endpoints)."""

    def cancel_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel invoice (deprecated DELETE) (DELETE /v2/invoices/{id}). Deprecated."""
        return self._transport.request(
            "DELETE",
            "/invoices/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            unwrap_mode="raw",
            options=options,
        )

    def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get invoice (GET /v2/invoices/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/{id}",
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
        """Cancel invoice (POST /v2/invoices/{id}/cancel)."""
        return self._transport.request(
            "POST",
            "/invoices/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            unwrap_mode="raw",
            options=options,
        )

    def request_cancellation_approval(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Ask the client to accept a pending cancellation (POST /v2/invoices/{id}/cancellation/approval-request)."""
        return self._transport.request(
            "POST",
            "/invoices/{id}/cancellation/approval-request",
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
        """Get invoice files (GET /v2/invoices/{id}/files)."""
        return self._transport.request(
            "GET",
            "/invoices/{id}/files",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def update_pdf_details(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Edit an invoice's PDF notes and fields (Colombia) (PUT /v2/invoices/{id}/pdf-details)."""
        return self._transport.request(
            "PUT",
            "/invoices/{id}/pdf-details",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            unwrap_mode="raw",
            options=options,
        )

    def send(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resend invoice email (POST /v2/invoices/{id}/send)."""
        return self._transport.request(
            "POST",
            "/invoices/{id}/send",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_support_documents(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List an invoice's support documents (GET /v2/invoices/{id}/support-documents)."""
        return self._transport.request(
            "GET",
            "/invoices/{id}/support-documents",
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
        """Upload an invoice support document (POST /v2/invoices/{id}/support-documents)."""
        return self._transport.request(
            "POST",
            "/invoices/{id}/support-documents",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="document.pdf")},
            form_fields={"documentType": document_type, "name": name, "description": description},
            content_type="multipart/form-data",
            options=options,
        )

    def list_drafts(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List draft invoices (GET /v2/invoices/draft)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/draft",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_drafts_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_drafts()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_drafts(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create_draft(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create draft invoice (pre-factura) (POST /v2/invoices/draft)."""
        return self._transport.request(
            "POST",
            "/invoices/draft",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete_draft(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete draft invoice (DELETE /v2/invoices/draft/{id})."""
        return self._transport.request(
            "DELETE",
            "/invoices/draft/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def retrieve_draft(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get draft invoice (GET /v2/invoices/draft/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/draft/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def update_draft(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update draft invoice (PUT /v2/invoices/draft/{id})."""
        return self._transport.request(
            "PUT",
            "/invoices/draft/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def preview_draft(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Generate draft preview PDF (pre-factura) (POST /v2/invoices/draft/{id}/preview)."""
        return self._transport.request(
            "POST",
            "/invoices/draft/{id}/preview",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def stamp_draft(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp draft invoice (finalize) (POST /v2/invoices/draft/{id}/stamp)."""
        return self._transport.request(
            "POST",
            "/invoices/draft/{id}/stamp",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_egress(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List egress invoices (GET /v2/invoices/egress)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/egress",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_egress_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_egress()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_egress(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create_egress(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create egress invoice (POST /v2/invoices/egress)."""
        return self._transport.request(
            "POST",
            "/invoices/egress",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_egress(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get egress invoice (GET /v2/invoices/egress/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/egress/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def run_end_of_month(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Trigger end-of-month global invoicing (POST /v2/invoices/eom/run)."""
        return self._transport.request(
            "POST",
            "/invoices/eom/run",
            params=params,
            body=body,
            options=options,
        )

    def list_errors(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List CFDI errors (GET /v2/invoices/errors)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/errors",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_errors_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_errors()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_errors(page_params, options=options)

        return auto_paging_iter(_fetch, params, "page")

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/invoices/health)."""
        return self._transport.request(
            "GET",
            "/invoices/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    def list_income(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List income invoices (GET /v2/invoices/income)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/income",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_income_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_income()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_income(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create_income(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create income invoice (POST /v2/invoices/income)."""
        return self._transport.request(
            "POST",
            "/invoices/income",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_income(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get income invoice (GET /v2/invoices/income/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/income/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def create_income_batch(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a batch of income invoices (POST /v2/invoices/income/batch)."""
        return self._transport.request(
            "POST",
            "/invoices/income/batch",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_income_batch(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get an income invoice batch (GET /v2/invoices/income/batch/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/income/batch/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def list_income_batch_items(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List the items of an income invoice batch (GET /v2/invoices/income/batch/{id}/items)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/income/batch/{id}/items",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_income_batch_items_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_income_batch_items()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_income_batch_items(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def list_payment_complements(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List payment complement invoices (GET /v2/invoices/payment)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/payment",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_payment_complements_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_payment_complements()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_payment_complements(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create_payment_complement(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create payment complement (complemento de pago) (POST /v2/invoices/payment)."""
        return self._transport.request(
            "POST",
            "/invoices/payment",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_payment_complement(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payment complement invoice (GET /v2/invoices/payment/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/payment/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def search(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search invoices (GET /v2/invoices/search)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/search",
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

    def list_transfers(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List transfer invoices (GET /v2/invoices/transfer)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/invoices/transfer",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_transfers_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_transfers()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_transfers(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create_transfer(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create transfer invoice (Carta Porte) (POST /v2/invoices/transfer)."""
        return self._transport.request(
            "POST",
            "/invoices/transfer",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_transfer(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get transfer invoice (GET /v2/invoices/transfer/{id})."""
        return self._transport.request(
            "GET",
            "/invoices/transfer/{id}",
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
        """Download an invoice PDF as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "pdf"
        raw = self._transport.request(
            "GET",
            "/invoices/{id}/files",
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
        """Download an invoice CFDI XML as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "xml"
        raw = self._transport.request(
            "GET",
            "/invoices/{id}/files",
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

    def get_download_urls(
        self,
        id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Request short-lived signed download URLs for an invoice (delivery=download)."""
        query = dict(params) if params else {}
        query["delivery"] = "download"
        return self._transport.request(
            "GET",
            "/invoices/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
        )


class AsyncInvoicesResource(AsyncResource):
    """Asynchronous gigstack API v2 Invoices resource (35 endpoints)."""

    async def cancel_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel invoice (deprecated DELETE) (DELETE /v2/invoices/{id}). Deprecated."""
        return await self._transport.request(
            "DELETE",
            "/invoices/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            unwrap_mode="raw",
            options=options,
        )

    async def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get invoice (GET /v2/invoices/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/{id}",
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
        """Cancel invoice (POST /v2/invoices/{id}/cancel)."""
        return await self._transport.request(
            "POST",
            "/invoices/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            unwrap_mode="raw",
            options=options,
        )

    async def request_cancellation_approval(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Ask the client to accept a pending cancellation (POST /v2/invoices/{id}/cancellation/approval-request)."""
        return await self._transport.request(
            "POST",
            "/invoices/{id}/cancellation/approval-request",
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
        """Get invoice files (GET /v2/invoices/{id}/files)."""
        return await self._transport.request(
            "GET",
            "/invoices/{id}/files",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def update_pdf_details(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Edit an invoice's PDF notes and fields (Colombia) (PUT /v2/invoices/{id}/pdf-details)."""
        return await self._transport.request(
            "PUT",
            "/invoices/{id}/pdf-details",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            unwrap_mode="raw",
            options=options,
        )

    async def send(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resend invoice email (POST /v2/invoices/{id}/send)."""
        return await self._transport.request(
            "POST",
            "/invoices/{id}/send",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_support_documents(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List an invoice's support documents (GET /v2/invoices/{id}/support-documents)."""
        return await self._transport.request(
            "GET",
            "/invoices/{id}/support-documents",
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
        """Upload an invoice support document (POST /v2/invoices/{id}/support-documents)."""
        return await self._transport.request(
            "POST",
            "/invoices/{id}/support-documents",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="document.pdf")},
            form_fields={"documentType": document_type, "name": name, "description": description},
            content_type="multipart/form-data",
            options=options,
        )

    async def list_drafts(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List draft invoices (GET /v2/invoices/draft)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/draft",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_drafts_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_drafts()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_drafts(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create_draft(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create draft invoice (pre-factura) (POST /v2/invoices/draft)."""
        return await self._transport.request(
            "POST",
            "/invoices/draft",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete_draft(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete draft invoice (DELETE /v2/invoices/draft/{id})."""
        return await self._transport.request(
            "DELETE",
            "/invoices/draft/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def retrieve_draft(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get draft invoice (GET /v2/invoices/draft/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/draft/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def update_draft(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update draft invoice (PUT /v2/invoices/draft/{id})."""
        return await self._transport.request(
            "PUT",
            "/invoices/draft/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def preview_draft(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Generate draft preview PDF (pre-factura) (POST /v2/invoices/draft/{id}/preview)."""
        return await self._transport.request(
            "POST",
            "/invoices/draft/{id}/preview",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def stamp_draft(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Stamp draft invoice (finalize) (POST /v2/invoices/draft/{id}/stamp)."""
        return await self._transport.request(
            "POST",
            "/invoices/draft/{id}/stamp",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_egress(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List egress invoices (GET /v2/invoices/egress)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/egress",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_egress_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_egress()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_egress(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create_egress(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create egress invoice (POST /v2/invoices/egress)."""
        return await self._transport.request(
            "POST",
            "/invoices/egress",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_egress(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get egress invoice (GET /v2/invoices/egress/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/egress/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def run_end_of_month(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Trigger end-of-month global invoicing (POST /v2/invoices/eom/run)."""
        return await self._transport.request(
            "POST",
            "/invoices/eom/run",
            params=params,
            body=body,
            options=options,
        )

    async def list_errors(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List CFDI errors (GET /v2/invoices/errors)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/errors",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_errors_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_errors()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_errors(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "page")

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/invoices/health)."""
        return await self._transport.request(
            "GET",
            "/invoices/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    async def list_income(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List income invoices (GET /v2/invoices/income)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/income",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_income_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_income()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_income(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create_income(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create income invoice (POST /v2/invoices/income)."""
        return await self._transport.request(
            "POST",
            "/invoices/income",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_income(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get income invoice (GET /v2/invoices/income/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/income/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def create_income_batch(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a batch of income invoices (POST /v2/invoices/income/batch)."""
        return await self._transport.request(
            "POST",
            "/invoices/income/batch",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_income_batch(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get an income invoice batch (GET /v2/invoices/income/batch/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/income/batch/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def list_income_batch_items(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List the items of an income invoice batch (GET /v2/invoices/income/batch/{id}/items)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/income/batch/{id}/items",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_income_batch_items_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_income_batch_items()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_income_batch_items(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def list_payment_complements(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List payment complement invoices (GET /v2/invoices/payment)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/payment",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_payment_complements_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_payment_complements()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_payment_complements(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create_payment_complement(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create payment complement (complemento de pago) (POST /v2/invoices/payment)."""
        return await self._transport.request(
            "POST",
            "/invoices/payment",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_payment_complement(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payment complement invoice (GET /v2/invoices/payment/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/payment/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def search(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search invoices (GET /v2/invoices/search)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/search",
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

    async def list_transfers(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List transfer invoices (GET /v2/invoices/transfer)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/invoices/transfer",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_transfers_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_transfers()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_transfers(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create_transfer(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create transfer invoice (Carta Porte) (POST /v2/invoices/transfer)."""
        return await self._transport.request(
            "POST",
            "/invoices/transfer",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_transfer(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get transfer invoice (GET /v2/invoices/transfer/{id})."""
        return await self._transport.request(
            "GET",
            "/invoices/transfer/{id}",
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
        """Download an invoice PDF as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "pdf"
        raw = await self._transport.request(
            "GET",
            "/invoices/{id}/files",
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
        """Download an invoice CFDI XML as decoded binary bytes."""
        query = dict(params) if params else {}
        query["file_type"] = "xml"
        raw = await self._transport.request(
            "GET",
            "/invoices/{id}/files",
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

    async def get_download_urls(
        self,
        id: str,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Request short-lived signed download URLs for an invoice (delivery=download)."""
        query = dict(params) if params else {}
        query["delivery"] = "download"
        return await self._transport.request(
            "GET",
            "/invoices/{id}/files",
            path_params={"id": id},
            params=query,
            options=options,
        )
