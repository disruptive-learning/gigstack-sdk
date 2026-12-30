/**
 * Integrations resource (38 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { CursorListParams } from "../types/index.js";

export class IntegrationsResource extends Resource {
  /**
   * Read stored integration settings
   *
   * `GET /v2/teams/{id}/integrations/{provider}` (`getAccountIntegration`)
   */
  async retrieve(id: string, provider: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/{provider}",
      pathParams: { id, provider },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update provider settings
   *
   * `PATCH /v2/teams/{id}/integrations/{provider}/settings` (`updateAccountIntegrationSettings`)
   */
  async updateSettings(id: string, provider: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/teams/{id}/integrations/{provider}/settings",
      pathParams: { id, provider },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List Airtable bases
   *
   * `GET /v2/teams/{id}/integrations/airtable/bases` (`listAirtableBases`)
   */
  async listAirtableBases(id: string, params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/teams/{id}/integrations/airtable/bases",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listAirtableBases` (`cursor` pagination).
   */
  listAirtableBasesAutoPaging(id: string, params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listAirtableBases(id, nextParams, options),
    );
  }

  /**
   * List Airtable tables and fields
   *
   * `GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/tables` (`listAirtableTables`)
   */
  async listAirtableTables(id: string, baseId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/airtable/bases/{baseId}/tables",
      pathParams: { id, baseId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Inspect remote Airtable webhooks
   *
   * `GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote` (`listAirtableRemoteWebhooks`)
   */
  async listAirtableRemoteWebhooks(id: string, baseId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote",
      pathParams: { id, baseId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect Airtable imports across modes
   *
   * `POST /v2/teams/{id}/integrations/airtable/disconnect` (`disconnectAirtable`)
   */
  async disconnectAirtable(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/airtable/disconnect",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read an Airtable operation
   *
   * `GET /v2/teams/{id}/integrations/airtable/operations/{operationId}` (`getAirtableOperation`)
   */
  async retrieveAirtableOperation(id: string, operationId: string, params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/teams/{id}/integrations/airtable/operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `retrieveAirtableOperation` (`cursor` pagination).
   */
  retrieveAirtableOperationAutoPaging(id: string, operationId: string, params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.retrieveAirtableOperation(id, operationId, nextParams, options),
    );
  }

  /**
   * Reconcile Airtable without replaying writes
   *
   * `POST /v2/teams/{id}/integrations/airtable/operations/{operationId}/reconcile` (`reconcileAirtableOperation`)
   */
  async reconcileAirtableOperation(id: string, operationId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/airtable/operations/{operationId}/reconcile",
      pathParams: { id, operationId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List Airtable import mappings
   *
   * `GET /v2/teams/{id}/integrations/airtable/webhooks` (`listAirtableWebhooks`)
   */
  async listAirtableWebhooks(id: string, params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/teams/{id}/integrations/airtable/webhooks",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listAirtableWebhooks` (`cursor` pagination).
   */
  listAirtableWebhooksAutoPaging(id: string, params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listAirtableWebhooks(id, nextParams, options),
    );
  }

  /**
   * Register an Airtable import mapping
   *
   * `POST /v2/teams/{id}/integrations/airtable/webhooks` (`registerAirtableWebhook`)
   */
  async registerAirtableWebhook(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/airtable/webhooks",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Remove an Airtable import mapping
   *
   * `DELETE /v2/teams/{id}/integrations/airtable/webhooks/{webhookId}` (`unregisterAirtableWebhook`)
   */
  async unregisterAirtableWebhook(id: string, webhookId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/integrations/airtable/webhooks/{webhookId}",
      pathParams: { id, webhookId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List account integration capabilities
   *
   * `GET /v2/teams/{id}/integrations/catalog` (`listAccountIntegrations`)
   */
  async listCatalog(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/catalog",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect NetSuite (deprecated DELETE)
   *
   * `DELETE /v2/teams/{id}/integrations/netsuite/connection` (`accountNetsuiteDisconnect`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async disconnectNetsuiteLegacy(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/integrations/netsuite/connection",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect NetSuite
   *
   * `POST /v2/teams/{id}/integrations/netsuite/disconnect` (`disconnectNetsuite`)
   */
  async disconnectNetsuite(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/netsuite/disconnect",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Resync an invoice to NetSuite
   *
   * `POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync` (`accountNetsuiteResync`)
   */
  async resyncNetsuiteInvoice(id: string, invoiceId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync",
      pathParams: { id, invoiceId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get an invoice NetSuite sync status
   *
   * `GET /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync` (`accountNetsuiteSyncStatus`)
   */
  async getNetsuiteInvoiceSyncStatus(id: string, invoiceId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync",
      pathParams: { id, invoiceId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Sync an invoice to NetSuite
   *
   * `POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync` (`accountNetsuiteSync`)
   */
  async syncNetsuiteInvoice(id: string, invoiceId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync",
      pathParams: { id, invoiceId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get NetSuite item settings
   *
   * `GET /v2/teams/{id}/integrations/netsuite/items` (`accountNetsuiteItemsConfig`)
   */
  async getNetsuiteItemsConfig(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/netsuite/items",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Preview a NetSuite item rule
   *
   * `POST /v2/teams/{id}/integrations/netsuite/items/preview` (`accountNetsuiteItemsPreview`)
   */
  async previewNetsuiteItems(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/netsuite/items/preview",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Save a NetSuite item rule
   *
   * `POST /v2/teams/{id}/integrations/netsuite/items/rules` (`accountNetsuiteItemsRule`)
   */
  async upsertNetsuiteItemsRule(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/netsuite/items/rules",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Test the NetSuite connection
   *
   * `POST /v2/teams/{id}/integrations/netsuite/ping` (`accountNetsuitePing`)
   */
  async pingNetsuite(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/netsuite/ping",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get NetSuite connection status
   *
   * `GET /v2/teams/{id}/integrations/netsuite/status` (`accountNetsuiteStatus`)
   */
  async getNetsuiteStatus(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/netsuite/status",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List NetSuite syncs
   *
   * `GET /v2/teams/{id}/integrations/netsuite/syncs` (`accountNetsuiteSyncs`)
   */
  async listNetsuiteSyncs(id: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/netsuite/syncs",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect the Shopify app
   *
   * `DELETE /v2/teams/{id}/integrations/shopify-app` (`unlinkShopifyApp`)
   */
  async unlinkShopifyApp(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/integrations/shopify-app",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Link the Shopify app to a team
   *
   * `PUT /v2/teams/{id}/integrations/shopify-app` (`linkShopifyApp`)
   */
  async linkShopifyApp(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/teams/{id}/integrations/shopify-app",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read Stripe connection
   *
   * `GET /v2/teams/{id}/integrations/stripe/connection` (`getStripeConnectionV2`)
   */
  async getStripeConnection(id: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/stripe/connection",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Prepare Stripe connection
   *
   * `POST /v2/teams/{id}/integrations/stripe/connection-sessions` (`prepareStripeConnectionV2`)
   */
  async prepareStripeConnection(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/stripe/connection-sessions",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel untouched Stripe setup
   *
   * `POST /v2/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel` (`cancelStripeConnectionV2`)
   */
  async cancelStripeConnection(id: string, operationId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel",
      pathParams: { id, operationId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Remove local Stripe credentials
   *
   * `POST /v2/teams/{id}/integrations/stripe/disconnect` (`disconnectStripeLocalV2`)
   */
  async disconnectStripe(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/stripe/disconnect",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read saved Stripe operation
   *
   * `GET /v2/teams/{id}/integrations/stripe/operations/{operationId}` (`getStripeConnectionOperationV2`)
   */
  async retrieveStripeOperation(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/stripe/operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Create a Standard Stripe account
   *
   * `POST /v2/teams/{id}/integrations/stripe/standard-accounts` (`createStripeStandardAccountV2`)
   */
  async createStripeStandardAccount(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/stripe/standard-accounts",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Refresh Standard Stripe account activation
   *
   * `POST /v2/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh` (`refreshStripeStandardAccountV2`)
   */
  async refreshStripeStandardAccount(id: string, accountId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh",
      pathParams: { id, accountId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect Zettle (deprecated DELETE)
   *
   * `DELETE /v2/teams/{id}/integrations/zettle/connection` (`accountZettleDisconnect`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async disconnectZettleLegacy(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/integrations/zettle/connection",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update Zettle connection settings
   *
   * `PATCH /v2/teams/{id}/integrations/zettle/connection-settings` (`accountZettleSettings`)
   */
  async updateZettleSettings(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/teams/{id}/integrations/zettle/connection-settings",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect Zettle
   *
   * `POST /v2/teams/{id}/integrations/zettle/disconnect` (`disconnectZettle`)
   */
  async disconnectZettle(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/zettle/disconnect",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get Zettle connection status
   *
   * `GET /v2/teams/{id}/integrations/zettle/status` (`accountZettleStatus`)
   */
  async getZettleStatus(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integrations/zettle/status",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Run a Zettle sync
   *
   * `POST /v2/teams/{id}/integrations/zettle/sync` (`accountZettleSync`)
   */
  async syncZettle(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integrations/zettle/sync",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get stored integration status
   *
   * `GET /v2/teams/integrations` (`getTeamIntegrations`)
   */
  async listTeamIntegrations(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/integrations",
      unwrapMode: "data",
      options,
    });
  }

}
