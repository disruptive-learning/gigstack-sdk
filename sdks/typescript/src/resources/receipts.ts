/**
 * Receipts resource (10 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { HealthResponse, NextListParams, PageSearchParams, Receipt } from "../types/index.js";

export class ReceiptsResource extends Resource {
  /**
   * List receipts
   *
   * `GET /v2/receipts` (`listReceipts`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<Receipt>> {
    return this.transport.request<Page<Receipt>>({
      method: "GET",
      path: "/receipts",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Receipt> {
    return createAutoPaginator<Receipt, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create receipt
   *
   * `POST /v2/receipts` (`createReceipts`)
   */
  async create(params: Record<string, unknown>, options?: RequestOptions): Promise<Receipt> {
    return this.transport.request<Receipt>({
      method: "POST",
      path: "/receipts",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel receipt (deprecated DELETE)
   *
   * `DELETE /v2/receipts/{id}` (`deleteReceiptsById`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/receipts/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get receipt
   *
   * `GET /v2/receipts/{id}` (`getReceiptsById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Receipt> {
    return this.transport.request<Receipt>({
      method: "GET",
      path: "/receipts/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel receipt
   *
   * `POST /v2/receipts/{id}/cancel` (`cancelReceiptById`)
   */
  async cancel(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/receipts/{id}/cancel",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reopen receipt
   *
   * `POST /v2/receipts/{id}/reopen` (`createReceiptsByIdReopen`)
   */
  async reopen(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/receipts/{id}/reopen",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Stamp receipt
   *
   * `POST /v2/receipts/{id}/stamp` (`createReceiptsByIdStamp`)
   */
  async stamp(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/receipts/{id}/stamp",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Create receipts for paid payments
   *
   * `POST /v2/receipts/from-payments` (`createReceiptsFromPayments`)
   */
  async createFromPayments(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/receipts/from-payments",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Health check
   *
   * `GET /v2/receipts/health` (`receiptsHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/receipts/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Search receipts
   *
   * `GET /v2/receipts/search` (`getReceiptsSearch`)
   */
  async search(params?: PageSearchParams, options?: RequestOptions): Promise<Page<Receipt>> {
    return this.transport.request<Page<Receipt>>({
      method: "GET",
      path: "/receipts/search",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "page",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `search` (`page` pagination).
   */
  searchAutoPaging(params?: PageSearchParams, options?: RequestOptions): AutoPaginator<Receipt> {
    return createAutoPaginator<Receipt, PageSearchParams>("page", params, (nextParams) =>
      this.search(nextParams, options),
    );
  }

}
