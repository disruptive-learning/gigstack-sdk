from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import FileInput, coerce_file_upload
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class PaymentsResource(SyncResource):
    """Synchronous gigstack API v2 Payments resource (30 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List payments (GET /v2/payments)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/payments",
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

    def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel payment (deprecated DELETE) (DELETE /v2/payments/{id}). Deprecated."""
        return self._transport.request(
            "DELETE",
            "/payments/{id}",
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
        """Get payment (GET /v2/payments/{id})."""
        return self._transport.request(
            "GET",
            "/payments/{id}",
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
        """Update payment (PUT /v2/payments/{id})."""
        return self._transport.request(
            "PUT",
            "/payments/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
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
        """Cancel payment (POST /v2/payments/{id}/cancel)."""
        return self._transport.request(
            "POST",
            "/payments/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def mark_paid(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Mark payment as paid (POST /v2/payments/{id}/paid)."""
        return self._transport.request(
            "POST",
            "/payments/{id}/paid",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def refund(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Refund payment (POST /v2/payments/{id}/refund)."""
        return self._transport.request(
            "POST",
            "/payments/{id}/refund",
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
        """List a payment's support documents (GET /v2/payments/{id}/support-documents)."""
        return self._transport.request(
            "GET",
            "/payments/{id}/support-documents",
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
        """Upload a payment support document (POST /v2/payments/{id}/support-documents)."""
        return self._transport.request(
            "POST",
            "/payments/{id}/support-documents",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="document.pdf")},
            form_fields={"documentType": document_type, "name": name, "description": description},
            content_type="multipart/form-data",
            options=options,
        )

    def retrieve_reminder_operation(
        self,
        payment_id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a payment reminder operation (GET /v2/payments/{paymentId}/reminder-operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/payments/{paymentId}/reminder-operations/{operationId}",
            path_params={"paymentId": payment_id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def continue_reminder_operation(
        self,
        payment_id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Continue a payment reminder operation (POST /v2/payments/{paymentId}/reminder-operations/{operationId}/continue)."""
        return self._transport.request(
            "POST",
            "/payments/{paymentId}/reminder-operations/{operationId}/continue",
            path_params={"paymentId": payment_id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def reconcile_reminder_operation(
        self,
        payment_id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile a payment reminder operation (POST /v2/payments/{paymentId}/reminder-operations/{operationId}/reconcile)."""
        return self._transport.request(
            "POST",
            "/payments/{paymentId}/reminder-operations/{operationId}/reconcile",
            path_params={"paymentId": payment_id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def prepare_reminder_recovery(
        self,
        payment_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare a payment reminder recovery (POST /v2/payments/{paymentId}/reminder-recoveries)."""
        return self._transport.request(
            "POST",
            "/payments/{paymentId}/reminder-recoveries",
            path_params={"paymentId": payment_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_reminders(
        self,
        payment_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payment reminder configuration (GET /v2/payments/{paymentId}/reminders)."""
        return self._transport.request(
            "GET",
            "/payments/{paymentId}/reminders",
            path_params={"paymentId": payment_id},
            params=params,
            options=options,
        )

    def replace_reminders(
        self,
        payment_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Replace payment reminder configuration (PUT /v2/payments/{paymentId}/reminders)."""
        return self._transport.request(
            "PUT",
            "/payments/{paymentId}/reminders",
            path_params={"paymentId": payment_id},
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
        """Health check (GET /v2/payments/health)."""
        return self._transport.request(
            "GET",
            "/payments/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    def list_links(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List reusable payment links (GET /v2/payments/links)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/payments/links",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_links_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_links()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_links(page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def create_link(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create reusable payment link (POST /v2/payments/links)."""
        return self._transport.request(
            "POST",
            "/payments/links",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete_link(
        self,
        link_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete reusable payment link (DELETE /v2/payments/links/{linkId})."""
        return self._transport.request(
            "DELETE",
            "/payments/links/{linkId}",
            path_params={"linkId": link_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_link(
        self,
        link_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get reusable payment link (GET /v2/payments/links/{linkId})."""
        return self._transport.request(
            "GET",
            "/payments/links/{linkId}",
            path_params={"linkId": link_id},
            params=params,
            options=options,
        )

    def update_link(
        self,
        link_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update reusable payment link (PATCH /v2/payments/links/{linkId})."""
        return self._transport.request(
            "PATCH",
            "/payments/links/{linkId}",
            path_params={"linkId": link_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_link_history(
        self,
        link_id: str,
        resource_type: str,
        resource_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read an authorized historical invoice or receipt (GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId})."""
        return self._transport.request(
            "GET",
            "/payments/links/{linkId}/history/{resourceType}/{resourceId}",
            path_params={"linkId": link_id, "resourceType": resource_type, "resourceId": resource_id},
            params=params,
            options=options,
        )

    def get_link_history_file(
        self,
        link_id: str,
        resource_type: str,
        resource_id: str,
        file_type: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read an existing authorized historical PDF or XML (GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType})."""
        return self._transport.request(
            "GET",
            "/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType}",
            path_params={"linkId": link_id, "resourceType": resource_type, "resourceId": resource_id, "fileType": file_type},
            params=params,
            options=options,
        )

    def retrieve_link_operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read payment-link operation (GET /v2/payments/links/operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/payments/links/operations/{operationId}",
            path_params={"operationId": operation_id},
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
        """Register payment (you were already paid) (POST /v2/payments/register)."""
        return self._transport.request(
            "POST",
            "/payments/register",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def create_register_batch(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register a batch of payments (POST /v2/payments/register/batch)."""
        return self._transport.request(
            "POST",
            "/payments/register/batch",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_register_batch(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a payment batch (GET /v2/payments/register/batch/{id})."""
        return self._transport.request(
            "GET",
            "/payments/register/batch/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def list_register_batch_items(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List the items of a payment batch (GET /v2/payments/register/batch/{id}/items)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/payments/register/batch/{id}/items",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_register_batch_items_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_register_batch_items()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_register_batch_items(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def request(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Request payment (you want to get paid) (POST /v2/payments/request)."""
        return self._transport.request(
            "POST",
            "/payments/request",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def search(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search payments (GET /v2/payments/search)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/payments/search",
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


class AsyncPaymentsResource(AsyncResource):
    """Asynchronous gigstack API v2 Payments resource (30 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List payments (GET /v2/payments)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/payments",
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

    async def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel payment (deprecated DELETE) (DELETE /v2/payments/{id}). Deprecated."""
        return await self._transport.request(
            "DELETE",
            "/payments/{id}",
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
        """Get payment (GET /v2/payments/{id})."""
        return await self._transport.request(
            "GET",
            "/payments/{id}",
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
        """Update payment (PUT /v2/payments/{id})."""
        return await self._transport.request(
            "PUT",
            "/payments/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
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
        """Cancel payment (POST /v2/payments/{id}/cancel)."""
        return await self._transport.request(
            "POST",
            "/payments/{id}/cancel",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def mark_paid(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Mark payment as paid (POST /v2/payments/{id}/paid)."""
        return await self._transport.request(
            "POST",
            "/payments/{id}/paid",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def refund(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Refund payment (POST /v2/payments/{id}/refund)."""
        return await self._transport.request(
            "POST",
            "/payments/{id}/refund",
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
        """List a payment's support documents (GET /v2/payments/{id}/support-documents)."""
        return await self._transport.request(
            "GET",
            "/payments/{id}/support-documents",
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
        """Upload a payment support document (POST /v2/payments/{id}/support-documents)."""
        return await self._transport.request(
            "POST",
            "/payments/{id}/support-documents",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="document.pdf")},
            form_fields={"documentType": document_type, "name": name, "description": description},
            content_type="multipart/form-data",
            options=options,
        )

    async def retrieve_reminder_operation(
        self,
        payment_id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a payment reminder operation (GET /v2/payments/{paymentId}/reminder-operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/payments/{paymentId}/reminder-operations/{operationId}",
            path_params={"paymentId": payment_id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def continue_reminder_operation(
        self,
        payment_id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Continue a payment reminder operation (POST /v2/payments/{paymentId}/reminder-operations/{operationId}/continue)."""
        return await self._transport.request(
            "POST",
            "/payments/{paymentId}/reminder-operations/{operationId}/continue",
            path_params={"paymentId": payment_id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def reconcile_reminder_operation(
        self,
        payment_id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile a payment reminder operation (POST /v2/payments/{paymentId}/reminder-operations/{operationId}/reconcile)."""
        return await self._transport.request(
            "POST",
            "/payments/{paymentId}/reminder-operations/{operationId}/reconcile",
            path_params={"paymentId": payment_id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def prepare_reminder_recovery(
        self,
        payment_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare a payment reminder recovery (POST /v2/payments/{paymentId}/reminder-recoveries)."""
        return await self._transport.request(
            "POST",
            "/payments/{paymentId}/reminder-recoveries",
            path_params={"paymentId": payment_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_reminders(
        self,
        payment_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get payment reminder configuration (GET /v2/payments/{paymentId}/reminders)."""
        return await self._transport.request(
            "GET",
            "/payments/{paymentId}/reminders",
            path_params={"paymentId": payment_id},
            params=params,
            options=options,
        )

    async def replace_reminders(
        self,
        payment_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Replace payment reminder configuration (PUT /v2/payments/{paymentId}/reminders)."""
        return await self._transport.request(
            "PUT",
            "/payments/{paymentId}/reminders",
            path_params={"paymentId": payment_id},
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
        """Health check (GET /v2/payments/health)."""
        return await self._transport.request(
            "GET",
            "/payments/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    async def list_links(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List reusable payment links (GET /v2/payments/links)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/payments/links",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_links_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_links()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_links(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def create_link(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create reusable payment link (POST /v2/payments/links)."""
        return await self._transport.request(
            "POST",
            "/payments/links",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete_link(
        self,
        link_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete reusable payment link (DELETE /v2/payments/links/{linkId})."""
        return await self._transport.request(
            "DELETE",
            "/payments/links/{linkId}",
            path_params={"linkId": link_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_link(
        self,
        link_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get reusable payment link (GET /v2/payments/links/{linkId})."""
        return await self._transport.request(
            "GET",
            "/payments/links/{linkId}",
            path_params={"linkId": link_id},
            params=params,
            options=options,
        )

    async def update_link(
        self,
        link_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update reusable payment link (PATCH /v2/payments/links/{linkId})."""
        return await self._transport.request(
            "PATCH",
            "/payments/links/{linkId}",
            path_params={"linkId": link_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_link_history(
        self,
        link_id: str,
        resource_type: str,
        resource_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read an authorized historical invoice or receipt (GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId})."""
        return await self._transport.request(
            "GET",
            "/payments/links/{linkId}/history/{resourceType}/{resourceId}",
            path_params={"linkId": link_id, "resourceType": resource_type, "resourceId": resource_id},
            params=params,
            options=options,
        )

    async def get_link_history_file(
        self,
        link_id: str,
        resource_type: str,
        resource_id: str,
        file_type: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read an existing authorized historical PDF or XML (GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType})."""
        return await self._transport.request(
            "GET",
            "/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType}",
            path_params={"linkId": link_id, "resourceType": resource_type, "resourceId": resource_id, "fileType": file_type},
            params=params,
            options=options,
        )

    async def retrieve_link_operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read payment-link operation (GET /v2/payments/links/operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/payments/links/operations/{operationId}",
            path_params={"operationId": operation_id},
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
        """Register payment (you were already paid) (POST /v2/payments/register)."""
        return await self._transport.request(
            "POST",
            "/payments/register",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def create_register_batch(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register a batch of payments (POST /v2/payments/register/batch)."""
        return await self._transport.request(
            "POST",
            "/payments/register/batch",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_register_batch(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a payment batch (GET /v2/payments/register/batch/{id})."""
        return await self._transport.request(
            "GET",
            "/payments/register/batch/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def list_register_batch_items(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List the items of a payment batch (GET /v2/payments/register/batch/{id}/items)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/payments/register/batch/{id}/items",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_register_batch_items_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_register_batch_items()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_register_batch_items(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def request(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Request payment (you want to get paid) (POST /v2/payments/request)."""
        return await self._transport.request(
            "POST",
            "/payments/request",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def search(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search payments (GET /v2/payments/search)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/payments/search",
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
