from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class BillingResource(SyncResource):
    """Synchronous gigstack API v2 Billing resource (16 endpoints)."""

    def checkout(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Start legacy account plan checkout (POST /v2/teams/{id}/billing/checkout)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/checkout",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def activate_feature(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Turn a feature on for a team (pricing v3) (POST /v2/teams/{id}/billing/features)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/features",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def deactivate_feature(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Turn a feature off for a team (pricing v3) (POST /v2/teams/{id}/billing/features/deactivate)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/features/deactivate",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_fiscal(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read account fiscal details (GET /v2/teams/{id}/billing/fiscal)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/billing/fiscal",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def update_fiscal(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update account fiscal details (PATCH /v2/teams/{id}/billing/fiscal)."""
        return self._transport.request(
            "PATCH",
            "/teams/{id}/billing/fiscal",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def go_live(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Take a team live (pricing v3) (POST /v2/teams/{id}/billing/go-live)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/go-live",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_history(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List account billing invoices (GET /v2/teams/{id}/billing/history)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams/{id}/billing/history",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_history_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_history()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_history(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def retrieve_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read billing operation (GET /v2/teams/{id}/billing/operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/billing/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def cancel_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel an open account checkout (POST /v2/teams/{id}/billing/operations/{operationId}/cancel)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/operations/{operationId}/cancel",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def reconcile_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile billing operation (POST /v2/teams/{id}/billing/operations/{operationId}/reconcile)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/operations/{operationId}/reconcile",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def resolve_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Release uncertain billing operation (POST /v2/teams/{id}/billing/operations/{operationId}/resolve)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/operations/{operationId}/resolve",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_plans(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List eligible legacy account plans (GET /v2/teams/{id}/billing/plans)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/billing/plans",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def create_portal_session(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Open account billing portal (POST /v2/teams/{id}/billing/portal)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/portal",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_prices(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read Pricing v3 prices (GET /v2/teams/{id}/billing/prices)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/billing/prices",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def get_summary(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read account subscription and usage (GET /v2/teams/{id}/billing/summary)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/billing/summary",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def upgrade(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upgrade legacy account subscription (POST /v2/teams/{id}/billing/upgrade)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/billing/upgrade",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncBillingResource(AsyncResource):
    """Asynchronous gigstack API v2 Billing resource (16 endpoints)."""

    async def checkout(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Start legacy account plan checkout (POST /v2/teams/{id}/billing/checkout)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/checkout",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def activate_feature(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Turn a feature on for a team (pricing v3) (POST /v2/teams/{id}/billing/features)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/features",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def deactivate_feature(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Turn a feature off for a team (pricing v3) (POST /v2/teams/{id}/billing/features/deactivate)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/features/deactivate",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_fiscal(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read account fiscal details (GET /v2/teams/{id}/billing/fiscal)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/billing/fiscal",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def update_fiscal(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update account fiscal details (PATCH /v2/teams/{id}/billing/fiscal)."""
        return await self._transport.request(
            "PATCH",
            "/teams/{id}/billing/fiscal",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def go_live(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Take a team live (pricing v3) (POST /v2/teams/{id}/billing/go-live)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/go-live",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_history(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List account billing invoices (GET /v2/teams/{id}/billing/history)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams/{id}/billing/history",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_history_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_history()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_history(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def retrieve_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read billing operation (GET /v2/teams/{id}/billing/operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/billing/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def cancel_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel an open account checkout (POST /v2/teams/{id}/billing/operations/{operationId}/cancel)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/operations/{operationId}/cancel",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def reconcile_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile billing operation (POST /v2/teams/{id}/billing/operations/{operationId}/reconcile)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/operations/{operationId}/reconcile",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def resolve_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Release uncertain billing operation (POST /v2/teams/{id}/billing/operations/{operationId}/resolve)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/operations/{operationId}/resolve",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_plans(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List eligible legacy account plans (GET /v2/teams/{id}/billing/plans)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/billing/plans",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def create_portal_session(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Open account billing portal (POST /v2/teams/{id}/billing/portal)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/portal",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_prices(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read Pricing v3 prices (GET /v2/teams/{id}/billing/prices)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/billing/prices",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def get_summary(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read account subscription and usage (GET /v2/teams/{id}/billing/summary)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/billing/summary",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def upgrade(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upgrade legacy account subscription (POST /v2/teams/{id}/billing/upgrade)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/billing/upgrade",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
