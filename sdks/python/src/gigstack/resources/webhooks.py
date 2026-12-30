from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class WebhooksResource(SyncResource):
    """Synchronous gigstack API v2 Webhooks resource (13 endpoints)."""

    def list_delivery_logs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List webhook delivery logs (GET /v2/teams/{id}/webhook-deliveries)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams/{id}/webhook-deliveries",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_delivery_logs_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_delivery_logs()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_delivery_logs(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def retrieve_delivery_log(
        self,
        id: str,
        log_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read one webhook delivery log (GET /v2/teams/{id}/webhook-deliveries/{logId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/webhook-deliveries/{logId}",
            path_params={"id": id, "logId": log_id},
            params=params,
            options=options,
        )

    def retry_delivery(
        self,
        id: str,
        log_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retry a stored webhook event (POST /v2/teams/{id}/webhook-deliveries/{logId}/retry)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/webhook-deliveries/{logId}/retry",
            path_params={"id": id, "logId": log_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_manual_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read a webhook operation (GET /v2/teams/{id}/webhook-operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/webhook-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List webhooks (GET /v2/webhooks)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/webhooks",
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
        """Create webhook (POST /v2/webhooks)."""
        return self._transport.request(
            "POST",
            "/webhooks",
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
        """Delete webhook (DELETE /v2/webhooks/{id})."""
        return self._transport.request(
            "DELETE",
            "/webhooks/{id}",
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
        """Get webhook (GET /v2/webhooks/{id})."""
        return self._transport.request(
            "GET",
            "/webhooks/{id}",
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
        """Update webhook (PUT /v2/webhooks/{id})."""
        return self._transport.request(
            "PUT",
            "/webhooks/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def resend_current(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Send current resource state (POST /v2/webhooks/{id}/resend-current)."""
        return self._transport.request(
            "POST",
            "/webhooks/{id}/resend-current",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def test(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Send a test event (POST /v2/webhooks/{id}/test)."""
        return self._transport.request(
            "POST",
            "/webhooks/{id}/test",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_configuration_operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read webhook configuration operation (GET /v2/webhooks/configuration-operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/webhooks/configuration-operations/{operationId}",
            path_params={"operationId": operation_id},
            params=params,
            options=options,
        )

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/webhooks/health)."""
        return self._transport.request(
            "GET",
            "/webhooks/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )


class AsyncWebhooksResource(AsyncResource):
    """Asynchronous gigstack API v2 Webhooks resource (13 endpoints)."""

    async def list_delivery_logs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List webhook delivery logs (GET /v2/teams/{id}/webhook-deliveries)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams/{id}/webhook-deliveries",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_delivery_logs_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_delivery_logs()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_delivery_logs(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def retrieve_delivery_log(
        self,
        id: str,
        log_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read one webhook delivery log (GET /v2/teams/{id}/webhook-deliveries/{logId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/webhook-deliveries/{logId}",
            path_params={"id": id, "logId": log_id},
            params=params,
            options=options,
        )

    async def retry_delivery(
        self,
        id: str,
        log_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retry a stored webhook event (POST /v2/teams/{id}/webhook-deliveries/{logId}/retry)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/webhook-deliveries/{logId}/retry",
            path_params={"id": id, "logId": log_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_manual_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read a webhook operation (GET /v2/teams/{id}/webhook-operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/webhook-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List webhooks (GET /v2/webhooks)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/webhooks",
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
        """Create webhook (POST /v2/webhooks)."""
        return await self._transport.request(
            "POST",
            "/webhooks",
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
        """Delete webhook (DELETE /v2/webhooks/{id})."""
        return await self._transport.request(
            "DELETE",
            "/webhooks/{id}",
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
        """Get webhook (GET /v2/webhooks/{id})."""
        return await self._transport.request(
            "GET",
            "/webhooks/{id}",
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
        """Update webhook (PUT /v2/webhooks/{id})."""
        return await self._transport.request(
            "PUT",
            "/webhooks/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def resend_current(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Send current resource state (POST /v2/webhooks/{id}/resend-current)."""
        return await self._transport.request(
            "POST",
            "/webhooks/{id}/resend-current",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def test(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Send a test event (POST /v2/webhooks/{id}/test)."""
        return await self._transport.request(
            "POST",
            "/webhooks/{id}/test",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_configuration_operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read webhook configuration operation (GET /v2/webhooks/configuration-operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/webhooks/configuration-operations/{operationId}",
            path_params={"operationId": operation_id},
            params=params,
            options=options,
        )

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/webhooks/health)."""
        return await self._transport.request(
            "GET",
            "/webhooks/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )
