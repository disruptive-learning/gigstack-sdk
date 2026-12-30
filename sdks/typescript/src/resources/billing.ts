/**
 * Billing resource (16 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { CursorListParams } from "../types/index.js";

export class BillingResource extends Resource {
  /**
   * Start legacy account plan checkout
   *
   * `POST /v2/teams/{id}/billing/checkout` (`accountBillingCheckout`)
   */
  async checkout(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/checkout",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Turn a feature on for a team (pricing v3)
   *
   * `POST /v2/teams/{id}/billing/features` (`accountBillingFeatureActivate`)
   */
  async activateFeature(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/features",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Turn a feature off for a team (pricing v3)
   *
   * `POST /v2/teams/{id}/billing/features/deactivate` (`accountBillingFeatureDeactivate`)
   */
  async deactivateFeature(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/features/deactivate",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read account fiscal details
   *
   * `GET /v2/teams/{id}/billing/fiscal` (`accountBillingFiscalGet`)
   */
  async getFiscal(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/billing/fiscal",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update account fiscal details
   *
   * `PATCH /v2/teams/{id}/billing/fiscal` (`accountBillingFiscalUpdate`)
   */
  async updateFiscal(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/teams/{id}/billing/fiscal",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Take a team live (pricing v3)
   *
   * `POST /v2/teams/{id}/billing/go-live` (`accountBillingGoLive`)
   */
  async goLive(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/go-live",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List account billing invoices
   *
   * `GET /v2/teams/{id}/billing/history` (`accountBillingHistory`)
   */
  async listHistory(id: string, params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/teams/{id}/billing/history",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listHistory` (`cursor` pagination).
   */
  listHistoryAutoPaging(id: string, params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listHistory(id, nextParams, options),
    );
  }

  /**
   * Read billing operation
   *
   * `GET /v2/teams/{id}/billing/operations/{operationId}` (`accountBillingOperationGet`)
   */
  async retrieveOperation(id: string, operationId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/billing/operations/{operationId}",
      pathParams: { id, operationId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel an open account checkout
   *
   * `POST /v2/teams/{id}/billing/operations/{operationId}/cancel` (`accountBillingCheckoutCancel`)
   */
  async cancelOperation(id: string, operationId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/operations/{operationId}/cancel",
      pathParams: { id, operationId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reconcile billing operation
   *
   * `POST /v2/teams/{id}/billing/operations/{operationId}/reconcile` (`accountBillingReconcile`)
   */
  async reconcileOperation(id: string, operationId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/operations/{operationId}/reconcile",
      pathParams: { id, operationId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Release uncertain billing operation
   *
   * `POST /v2/teams/{id}/billing/operations/{operationId}/resolve` (`accountBillingResolve`)
   */
  async resolveOperation(id: string, operationId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/operations/{operationId}/resolve",
      pathParams: { id, operationId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List eligible legacy account plans
   *
   * `GET /v2/teams/{id}/billing/plans` (`accountBillingPlans`)
   */
  async listPlans(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/billing/plans",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Open account billing portal
   *
   * `POST /v2/teams/{id}/billing/portal` (`accountBillingPortal`)
   */
  async createPortalSession(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/portal",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read Pricing v3 prices
   *
   * `GET /v2/teams/{id}/billing/prices` (`accountBillingPrices`)
   */
  async getPrices(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/billing/prices",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read account subscription and usage
   *
   * `GET /v2/teams/{id}/billing/summary` (`accountBillingSummary`)
   */
  async getSummary(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/billing/summary",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upgrade legacy account subscription
   *
   * `POST /v2/teams/{id}/billing/upgrade` (`accountBillingUpgrade`)
   */
  async upgrade(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/billing/upgrade",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
