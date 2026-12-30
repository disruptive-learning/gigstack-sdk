from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class IntegrationsResource(SyncResource):
    """Synchronous gigstack API v2 Integrations resource (38 endpoints)."""

    def retrieve(
        self,
        id: str,
        provider: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read stored integration settings (GET /v2/teams/{id}/integrations/{provider})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/{provider}",
            path_params={"id": id, "provider": provider},
            params=params,
            options=options,
        )

    def update_settings(
        self,
        id: str,
        provider: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update provider settings (PATCH /v2/teams/{id}/integrations/{provider}/settings)."""
        return self._transport.request(
            "PATCH",
            "/teams/{id}/integrations/{provider}/settings",
            path_params={"id": id, "provider": provider},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_airtable_bases(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List Airtable bases (GET /v2/teams/{id}/integrations/airtable/bases)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/bases",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_airtable_bases_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_airtable_bases()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_airtable_bases(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def list_airtable_tables(
        self,
        id: str,
        base_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List Airtable tables and fields (GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/tables)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/bases/{baseId}/tables",
            path_params={"id": id, "baseId": base_id},
            params=params,
            options=options,
        )

    def list_airtable_remote_webhooks(
        self,
        id: str,
        base_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Inspect remote Airtable webhooks (GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote",
            path_params={"id": id, "baseId": base_id},
            params=params,
            options=options,
        )

    def disconnect_airtable(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Airtable imports across modes (POST /v2/teams/{id}/integrations/airtable/disconnect)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/airtable/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_airtable_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Read an Airtable operation (GET /v2/teams/{id}/integrations/airtable/operations/{operationId})."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def retrieve_airtable_operation_auto_paging(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from retrieve_airtable_operation()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.retrieve_airtable_operation(id, operation_id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def reconcile_airtable_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile Airtable without replaying writes (POST /v2/teams/{id}/integrations/airtable/operations/{operationId}/reconcile)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/airtable/operations/{operationId}/reconcile",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_airtable_webhooks(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List Airtable import mappings (GET /v2/teams/{id}/integrations/airtable/webhooks)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/webhooks",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_airtable_webhooks_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_airtable_webhooks()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_airtable_webhooks(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def register_airtable_webhook(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register an Airtable import mapping (POST /v2/teams/{id}/integrations/airtable/webhooks)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/airtable/webhooks",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def unregister_airtable_webhook(
        self,
        id: str,
        webhook_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove an Airtable import mapping (DELETE /v2/teams/{id}/integrations/airtable/webhooks/{webhookId})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/airtable/webhooks/{webhookId}",
            path_params={"id": id, "webhookId": webhook_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_catalog(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List account integration capabilities (GET /v2/teams/{id}/integrations/catalog)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/catalog",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def disconnect_netsuite_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect NetSuite (deprecated DELETE) (DELETE /v2/teams/{id}/integrations/netsuite/connection). Deprecated."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/netsuite/connection",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def disconnect_netsuite(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect NetSuite (POST /v2/teams/{id}/integrations/netsuite/disconnect)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def resync_netsuite_invoice(
        self,
        id: str,
        invoice_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resync an invoice to NetSuite (POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync",
            path_params={"id": id, "invoiceId": invoice_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_netsuite_invoice_sync_status(
        self,
        id: str,
        invoice_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get an invoice NetSuite sync status (GET /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync",
            path_params={"id": id, "invoiceId": invoice_id},
            params=params,
            options=options,
        )

    def sync_netsuite_invoice(
        self,
        id: str,
        invoice_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Sync an invoice to NetSuite (POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync",
            path_params={"id": id, "invoiceId": invoice_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_netsuite_items_config(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get NetSuite item settings (GET /v2/teams/{id}/integrations/netsuite/items)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/items",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def preview_netsuite_items(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Preview a NetSuite item rule (POST /v2/teams/{id}/integrations/netsuite/items/preview)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/items/preview",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def upsert_netsuite_items_rule(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Save a NetSuite item rule (POST /v2/teams/{id}/integrations/netsuite/items/rules)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/items/rules",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def ping_netsuite(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Test the NetSuite connection (POST /v2/teams/{id}/integrations/netsuite/ping)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/ping",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_netsuite_status(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get NetSuite connection status (GET /v2/teams/{id}/integrations/netsuite/status)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/status",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def list_netsuite_syncs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List NetSuite syncs (GET /v2/teams/{id}/integrations/netsuite/syncs)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/syncs",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def unlink_shopify_app(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect the Shopify app (DELETE /v2/teams/{id}/integrations/shopify-app)."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/shopify-app",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def link_shopify_app(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Link the Shopify app to a team (PUT /v2/teams/{id}/integrations/shopify-app)."""
        return self._transport.request(
            "PUT",
            "/teams/{id}/integrations/shopify-app",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_stripe_connection(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read Stripe connection (GET /v2/teams/{id}/integrations/stripe/connection)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/stripe/connection",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def prepare_stripe_connection(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare Stripe connection (POST /v2/teams/{id}/integrations/stripe/connection-sessions)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/connection-sessions",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def cancel_stripe_connection(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel untouched Stripe setup (POST /v2/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def disconnect_stripe(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove local Stripe credentials (POST /v2/teams/{id}/integrations/stripe/disconnect)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_stripe_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read saved Stripe operation (GET /v2/teams/{id}/integrations/stripe/operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/stripe/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def create_stripe_standard_account(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a Standard Stripe account (POST /v2/teams/{id}/integrations/stripe/standard-accounts)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/standard-accounts",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def refresh_stripe_standard_account(
        self,
        id: str,
        account_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Refresh Standard Stripe account activation (POST /v2/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh",
            path_params={"id": id, "accountId": account_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def disconnect_zettle_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Zettle (deprecated DELETE) (DELETE /v2/teams/{id}/integrations/zettle/connection). Deprecated."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/zettle/connection",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def update_zettle_settings(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update Zettle connection settings (PATCH /v2/teams/{id}/integrations/zettle/connection-settings)."""
        return self._transport.request(
            "PATCH",
            "/teams/{id}/integrations/zettle/connection-settings",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def disconnect_zettle(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Zettle (POST /v2/teams/{id}/integrations/zettle/disconnect)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/zettle/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_zettle_status(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get Zettle connection status (GET /v2/teams/{id}/integrations/zettle/status)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integrations/zettle/status",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def sync_zettle(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Run a Zettle sync (POST /v2/teams/{id}/integrations/zettle/sync)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integrations/zettle/sync",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_team_integrations(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get stored integration status (GET /v2/teams/integrations)."""
        return self._transport.request(
            "GET",
            "/teams/integrations",
            params=params,
            options=options,
        )


class AsyncIntegrationsResource(AsyncResource):
    """Asynchronous gigstack API v2 Integrations resource (38 endpoints)."""

    async def retrieve(
        self,
        id: str,
        provider: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read stored integration settings (GET /v2/teams/{id}/integrations/{provider})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/{provider}",
            path_params={"id": id, "provider": provider},
            params=params,
            options=options,
        )

    async def update_settings(
        self,
        id: str,
        provider: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update provider settings (PATCH /v2/teams/{id}/integrations/{provider}/settings)."""
        return await self._transport.request(
            "PATCH",
            "/teams/{id}/integrations/{provider}/settings",
            path_params={"id": id, "provider": provider},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_airtable_bases(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List Airtable bases (GET /v2/teams/{id}/integrations/airtable/bases)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/bases",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_airtable_bases_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_airtable_bases()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_airtable_bases(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def list_airtable_tables(
        self,
        id: str,
        base_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List Airtable tables and fields (GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/tables)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/bases/{baseId}/tables",
            path_params={"id": id, "baseId": base_id},
            params=params,
            options=options,
        )

    async def list_airtable_remote_webhooks(
        self,
        id: str,
        base_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Inspect remote Airtable webhooks (GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote",
            path_params={"id": id, "baseId": base_id},
            params=params,
            options=options,
        )

    async def disconnect_airtable(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Airtable imports across modes (POST /v2/teams/{id}/integrations/airtable/disconnect)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/airtable/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_airtable_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Read an Airtable operation (GET /v2/teams/{id}/integrations/airtable/operations/{operationId})."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def retrieve_airtable_operation_auto_paging(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from retrieve_airtable_operation()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.retrieve_airtable_operation(id, operation_id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def reconcile_airtable_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile Airtable without replaying writes (POST /v2/teams/{id}/integrations/airtable/operations/{operationId}/reconcile)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/airtable/operations/{operationId}/reconcile",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_airtable_webhooks(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List Airtable import mappings (GET /v2/teams/{id}/integrations/airtable/webhooks)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams/{id}/integrations/airtable/webhooks",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_airtable_webhooks_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_airtable_webhooks()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_airtable_webhooks(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def register_airtable_webhook(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register an Airtable import mapping (POST /v2/teams/{id}/integrations/airtable/webhooks)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/airtable/webhooks",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def unregister_airtable_webhook(
        self,
        id: str,
        webhook_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove an Airtable import mapping (DELETE /v2/teams/{id}/integrations/airtable/webhooks/{webhookId})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/airtable/webhooks/{webhookId}",
            path_params={"id": id, "webhookId": webhook_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_catalog(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List account integration capabilities (GET /v2/teams/{id}/integrations/catalog)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/catalog",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def disconnect_netsuite_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect NetSuite (deprecated DELETE) (DELETE /v2/teams/{id}/integrations/netsuite/connection). Deprecated."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/netsuite/connection",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def disconnect_netsuite(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect NetSuite (POST /v2/teams/{id}/integrations/netsuite/disconnect)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def resync_netsuite_invoice(
        self,
        id: str,
        invoice_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resync an invoice to NetSuite (POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync",
            path_params={"id": id, "invoiceId": invoice_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_netsuite_invoice_sync_status(
        self,
        id: str,
        invoice_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get an invoice NetSuite sync status (GET /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync",
            path_params={"id": id, "invoiceId": invoice_id},
            params=params,
            options=options,
        )

    async def sync_netsuite_invoice(
        self,
        id: str,
        invoice_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Sync an invoice to NetSuite (POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync",
            path_params={"id": id, "invoiceId": invoice_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_netsuite_items_config(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get NetSuite item settings (GET /v2/teams/{id}/integrations/netsuite/items)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/items",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def preview_netsuite_items(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Preview a NetSuite item rule (POST /v2/teams/{id}/integrations/netsuite/items/preview)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/items/preview",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def upsert_netsuite_items_rule(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Save a NetSuite item rule (POST /v2/teams/{id}/integrations/netsuite/items/rules)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/items/rules",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def ping_netsuite(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Test the NetSuite connection (POST /v2/teams/{id}/integrations/netsuite/ping)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/netsuite/ping",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_netsuite_status(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get NetSuite connection status (GET /v2/teams/{id}/integrations/netsuite/status)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/status",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def list_netsuite_syncs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List NetSuite syncs (GET /v2/teams/{id}/integrations/netsuite/syncs)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/netsuite/syncs",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def unlink_shopify_app(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect the Shopify app (DELETE /v2/teams/{id}/integrations/shopify-app)."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/shopify-app",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def link_shopify_app(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Link the Shopify app to a team (PUT /v2/teams/{id}/integrations/shopify-app)."""
        return await self._transport.request(
            "PUT",
            "/teams/{id}/integrations/shopify-app",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_stripe_connection(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read Stripe connection (GET /v2/teams/{id}/integrations/stripe/connection)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/stripe/connection",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def prepare_stripe_connection(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare Stripe connection (POST /v2/teams/{id}/integrations/stripe/connection-sessions)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/connection-sessions",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def cancel_stripe_connection(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel untouched Stripe setup (POST /v2/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def disconnect_stripe(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove local Stripe credentials (POST /v2/teams/{id}/integrations/stripe/disconnect)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_stripe_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read saved Stripe operation (GET /v2/teams/{id}/integrations/stripe/operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/stripe/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def create_stripe_standard_account(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a Standard Stripe account (POST /v2/teams/{id}/integrations/stripe/standard-accounts)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/standard-accounts",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def refresh_stripe_standard_account(
        self,
        id: str,
        account_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Refresh Standard Stripe account activation (POST /v2/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh",
            path_params={"id": id, "accountId": account_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def disconnect_zettle_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Zettle (deprecated DELETE) (DELETE /v2/teams/{id}/integrations/zettle/connection). Deprecated."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/integrations/zettle/connection",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def update_zettle_settings(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update Zettle connection settings (PATCH /v2/teams/{id}/integrations/zettle/connection-settings)."""
        return await self._transport.request(
            "PATCH",
            "/teams/{id}/integrations/zettle/connection-settings",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def disconnect_zettle(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Zettle (POST /v2/teams/{id}/integrations/zettle/disconnect)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/zettle/disconnect",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_zettle_status(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get Zettle connection status (GET /v2/teams/{id}/integrations/zettle/status)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integrations/zettle/status",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def sync_zettle(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Run a Zettle sync (POST /v2/teams/{id}/integrations/zettle/sync)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integrations/zettle/sync",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_team_integrations(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get stored integration status (GET /v2/teams/integrations)."""
        return await self._transport.request(
            "GET",
            "/teams/integrations",
            params=params,
            options=options,
        )
