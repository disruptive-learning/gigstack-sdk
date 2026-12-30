<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Integrations endpoints (38 operations).
 */
final class IntegrationsResource extends AbstractResource
{
    /**
     * Read stored integration settings
     *
     * GET /v2/teams/{id}/integrations/{provider} (getAccountIntegration)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, string $provider, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/{provider}', ['id' => $id, 'provider' => $provider]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update provider settings
     *
     * PATCH /v2/teams/{id}/integrations/{provider}/settings (updateAccountIntegrationSettings)
     *
     * @param array<string, mixed> $params
     */
    public function updateSettings(string $id, string $provider, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: $this->buildPath('/teams/{id}/integrations/{provider}/settings', ['id' => $id, 'provider' => $provider]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List Airtable bases
     *
     * GET /v2/teams/{id}/integrations/airtable/bases (listAirtableBases)
     *
     * @param array<string, mixed> $query
     */
    public function listAirtableBases(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/bases', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listAirtableBases().
     *
     * GET /v2/teams/{id}/integrations/airtable/bases (listAirtableBases)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAirtableBasesAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/bases', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * List Airtable tables and fields
     *
     * GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/tables (listAirtableTables)
     *
     * @param array<string, mixed> $query
     */
    public function listAirtableTables(string $id, string $baseId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/bases/{baseId}/tables', ['id' => $id, 'baseId' => $baseId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Inspect remote Airtable webhooks
     *
     * GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote (listAirtableRemoteWebhooks)
     *
     * @param array<string, mixed> $query
     */
    public function listAirtableRemoteWebhooks(string $id, string $baseId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote', ['id' => $id, 'baseId' => $baseId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect Airtable imports across modes
     *
     * POST /v2/teams/{id}/integrations/airtable/disconnect (disconnectAirtable)
     *
     * @param array<string, mixed> $params
     */
    public function disconnectAirtable(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/disconnect', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read an Airtable operation
     *
     * GET /v2/teams/{id}/integrations/airtable/operations/{operationId} (getAirtableOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveAirtableOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for retrieveAirtableOperation().
     *
     * GET /v2/teams/{id}/integrations/airtable/operations/{operationId} (getAirtableOperation)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function retrieveAirtableOperationAutoPaging(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Reconcile Airtable without replaying writes
     *
     * POST /v2/teams/{id}/integrations/airtable/operations/{operationId}/reconcile (reconcileAirtableOperation)
     *
     * @param array<string, mixed> $params
     */
    public function reconcileAirtableOperation(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/operations/{operationId}/reconcile', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List Airtable import mappings
     *
     * GET /v2/teams/{id}/integrations/airtable/webhooks (listAirtableWebhooks)
     *
     * @param array<string, mixed> $query
     */
    public function listAirtableWebhooks(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/webhooks', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listAirtableWebhooks().
     *
     * GET /v2/teams/{id}/integrations/airtable/webhooks (listAirtableWebhooks)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAirtableWebhooksAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/webhooks', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Register an Airtable import mapping
     *
     * POST /v2/teams/{id}/integrations/airtable/webhooks (registerAirtableWebhook)
     *
     * @param array<string, mixed> $params
     */
    public function registerAirtableWebhook(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/webhooks', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Remove an Airtable import mapping
     *
     * DELETE /v2/teams/{id}/integrations/airtable/webhooks/{webhookId} (unregisterAirtableWebhook)
     *
     * @param array<string, mixed> $params
     */
    public function unregisterAirtableWebhook(string $id, string $webhookId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/integrations/airtable/webhooks/{webhookId}', ['id' => $id, 'webhookId' => $webhookId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List account integration capabilities
     *
     * GET /v2/teams/{id}/integrations/catalog (listAccountIntegrations)
     *
     * @param array<string, mixed> $query
     */
    public function listCatalog(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/catalog', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect NetSuite (deprecated DELETE)
     *
     * DELETE /v2/teams/{id}/integrations/netsuite/connection (accountNetsuiteDisconnect)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function disconnectNetsuiteLegacy(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/connection', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect NetSuite
     *
     * POST /v2/teams/{id}/integrations/netsuite/disconnect (disconnectNetsuite)
     *
     * @param array<string, mixed> $params
     */
    public function disconnectNetsuite(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/disconnect', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Resync an invoice to NetSuite
     *
     * POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync (accountNetsuiteResync)
     *
     * @param array<string, mixed> $params
     */
    public function resyncNetsuiteInvoice(string $id, string $invoiceId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync', ['id' => $id, 'invoiceId' => $invoiceId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get an invoice NetSuite sync status
     *
     * GET /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync (accountNetsuiteSyncStatus)
     *
     * @param array<string, mixed> $query
     */
    public function getNetsuiteInvoiceSyncStatus(string $id, string $invoiceId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync', ['id' => $id, 'invoiceId' => $invoiceId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Sync an invoice to NetSuite
     *
     * POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync (accountNetsuiteSync)
     *
     * @param array<string, mixed> $params
     */
    public function syncNetsuiteInvoice(string $id, string $invoiceId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync', ['id' => $id, 'invoiceId' => $invoiceId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get NetSuite item settings
     *
     * GET /v2/teams/{id}/integrations/netsuite/items (accountNetsuiteItemsConfig)
     *
     * @param array<string, mixed> $query
     */
    public function getNetsuiteItemsConfig(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/items', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Preview a NetSuite item rule
     *
     * POST /v2/teams/{id}/integrations/netsuite/items/preview (accountNetsuiteItemsPreview)
     *
     * @param array<string, mixed> $params
     */
    public function previewNetsuiteItems(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/items/preview', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Save a NetSuite item rule
     *
     * POST /v2/teams/{id}/integrations/netsuite/items/rules (accountNetsuiteItemsRule)
     *
     * @param array<string, mixed> $params
     */
    public function upsertNetsuiteItemsRule(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/items/rules', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Test the NetSuite connection
     *
     * POST /v2/teams/{id}/integrations/netsuite/ping (accountNetsuitePing)
     *
     * @param array<string, mixed> $params
     */
    public function pingNetsuite(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/ping', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get NetSuite connection status
     *
     * GET /v2/teams/{id}/integrations/netsuite/status (accountNetsuiteStatus)
     *
     * @param array<string, mixed> $query
     */
    public function getNetsuiteStatus(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/status', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List NetSuite syncs
     *
     * GET /v2/teams/{id}/integrations/netsuite/syncs (accountNetsuiteSyncs)
     *
     * @param array<string, mixed> $query
     */
    public function listNetsuiteSyncs(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/netsuite/syncs', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect the Shopify app
     *
     * DELETE /v2/teams/{id}/integrations/shopify-app (unlinkShopifyApp)
     *
     * @param array<string, mixed> $query
     */
    public function unlinkShopifyApp(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/integrations/shopify-app', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Link the Shopify app to a team
     *
     * PUT /v2/teams/{id}/integrations/shopify-app (linkShopifyApp)
     *
     * @param array<string, mixed> $params
     */
    public function linkShopifyApp(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/teams/{id}/integrations/shopify-app', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read Stripe connection
     *
     * GET /v2/teams/{id}/integrations/stripe/connection (getStripeConnectionV2)
     *
     * @param array<string, mixed> $query
     */
    public function getStripeConnection(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/stripe/connection', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Prepare Stripe connection
     *
     * POST /v2/teams/{id}/integrations/stripe/connection-sessions (prepareStripeConnectionV2)
     *
     * @param array<string, mixed> $params
     */
    public function prepareStripeConnection(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/stripe/connection-sessions', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel untouched Stripe setup
     *
     * POST /v2/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel (cancelStripeConnectionV2)
     *
     * @param array<string, mixed> $params
     */
    public function cancelStripeConnection(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Remove local Stripe credentials
     *
     * POST /v2/teams/{id}/integrations/stripe/disconnect (disconnectStripeLocalV2)
     *
     * @param array<string, mixed> $params
     */
    public function disconnectStripe(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/stripe/disconnect', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read saved Stripe operation
     *
     * GET /v2/teams/{id}/integrations/stripe/operations/{operationId} (getStripeConnectionOperationV2)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveStripeOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/stripe/operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Create a Standard Stripe account
     *
     * POST /v2/teams/{id}/integrations/stripe/standard-accounts (createStripeStandardAccountV2)
     *
     * @param array<string, mixed> $params
     */
    public function createStripeStandardAccount(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/stripe/standard-accounts', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Refresh Standard Stripe account activation
     *
     * POST /v2/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh (refreshStripeStandardAccountV2)
     *
     * @param array<string, mixed> $params
     */
    public function refreshStripeStandardAccount(string $id, string $accountId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh', ['id' => $id, 'accountId' => $accountId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect Zettle (deprecated DELETE)
     *
     * DELETE /v2/teams/{id}/integrations/zettle/connection (accountZettleDisconnect)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function disconnectZettleLegacy(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/integrations/zettle/connection', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update Zettle connection settings
     *
     * PATCH /v2/teams/{id}/integrations/zettle/connection-settings (accountZettleSettings)
     *
     * @param array<string, mixed> $params
     */
    public function updateZettleSettings(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: $this->buildPath('/teams/{id}/integrations/zettle/connection-settings', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect Zettle
     *
     * POST /v2/teams/{id}/integrations/zettle/disconnect (disconnectZettle)
     *
     * @param array<string, mixed> $params
     */
    public function disconnectZettle(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/zettle/disconnect', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get Zettle connection status
     *
     * GET /v2/teams/{id}/integrations/zettle/status (accountZettleStatus)
     *
     * @param array<string, mixed> $query
     */
    public function getZettleStatus(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integrations/zettle/status', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Run a Zettle sync
     *
     * POST /v2/teams/{id}/integrations/zettle/sync (accountZettleSync)
     *
     * @param array<string, mixed> $params
     */
    public function syncZettle(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integrations/zettle/sync', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get stored integration status
     *
     * GET /v2/teams/integrations (getTeamIntegrations)
     *
     * @param array<string, mixed> $query
     */
    public function listTeamIntegrations(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/teams/integrations',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
