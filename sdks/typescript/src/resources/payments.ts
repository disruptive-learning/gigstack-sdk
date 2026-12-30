/**
 * Payments resource (30 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type FileUpload } from "../files.js";
import type { CursorListParams, HealthResponse, NextListParams, PageSearchParams, Payment } from "../types/index.js";

export class PaymentsResource extends Resource {
  /**
   * List payments
   *
   * `GET /v2/payments` (`listPayments`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<Payment>> {
    return this.transport.request<Page<Payment>>({
      method: "GET",
      path: "/payments",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Payment> {
    return createAutoPaginator<Payment, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Cancel payment (deprecated DELETE)
   *
   * `DELETE /v2/payments/{id}` (`deletePaymentsById`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/payments/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get payment
   *
   * `GET /v2/payments/{id}` (`getPaymentsById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Payment> {
    return this.transport.request<Payment>({
      method: "GET",
      path: "/payments/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update payment
   *
   * `PUT /v2/payments/{id}` (`updatePaymentsById`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/payments/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel payment
   *
   * `POST /v2/payments/{id}/cancel` (`cancelPaymentById`)
   */
  async cancel(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/{id}/cancel",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Mark payment as paid
   *
   * `POST /v2/payments/{id}/paid` (`createPaymentsByIdPaid`)
   */
  async markPaid(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/{id}/paid",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Refund payment
   *
   * `POST /v2/payments/{id}/refund` (`createPaymentsByIdRefund`)
   */
  async refund(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/{id}/refund",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List a payment's support documents
   *
   * `GET /v2/payments/{id}/support-documents` (`getPaymentsByIdSupportDocuments`)
   */
  async listSupportDocuments(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/{id}/support-documents",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upload a payment support document
   *
   * `POST /v2/payments/{id}/support-documents` (`createPaymentsByIdSupportDocuments`)
   */
  async uploadSupportDocument(id: string, params: { file: FileUpload | Blob | Uint8Array; documentType: string; name?: string; description?: string; [key: string]: unknown }, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/{id}/support-documents",
      pathParams: { id },
      body: params,
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get a payment reminder operation
   *
   * `GET /v2/payments/{paymentId}/reminder-operations/{operationId}` (`getPaymentReminderOperation`)
   */
  async retrieveReminderOperation(paymentId: string, operationId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/{paymentId}/reminder-operations/{operationId}",
      pathParams: { paymentId, operationId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Continue a payment reminder operation
   *
   * `POST /v2/payments/{paymentId}/reminder-operations/{operationId}/continue` (`continuePaymentReminderOperation`)
   */
  async continueReminderOperation(paymentId: string, operationId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/{paymentId}/reminder-operations/{operationId}/continue",
      pathParams: { paymentId, operationId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reconcile a payment reminder operation
   *
   * `POST /v2/payments/{paymentId}/reminder-operations/{operationId}/reconcile` (`reconcilePaymentReminderOperation`)
   */
  async reconcileReminderOperation(paymentId: string, operationId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/{paymentId}/reminder-operations/{operationId}/reconcile",
      pathParams: { paymentId, operationId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Prepare a payment reminder recovery
   *
   * `POST /v2/payments/{paymentId}/reminder-recoveries` (`preparePaymentReminderRecovery`)
   */
  async prepareReminderRecovery(paymentId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/{paymentId}/reminder-recoveries",
      pathParams: { paymentId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get payment reminder configuration
   *
   * `GET /v2/payments/{paymentId}/reminders` (`getPaymentReminderConfiguration`)
   */
  async getReminders(paymentId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/{paymentId}/reminders",
      pathParams: { paymentId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Replace payment reminder configuration
   *
   * `PUT /v2/payments/{paymentId}/reminders` (`replacePaymentReminderConfiguration`)
   */
  async replaceReminders(paymentId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/payments/{paymentId}/reminders",
      pathParams: { paymentId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Health check
   *
   * `GET /v2/payments/health` (`paymentsHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/payments/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * List reusable payment links
   *
   * `GET /v2/payments/links` (`listPaymentLinks`)
   */
  async listLinks(params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/payments/links",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listLinks` (`cursor` pagination).
   */
  listLinksAutoPaging(params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listLinks(nextParams, options),
    );
  }

  /**
   * Create reusable payment link
   *
   * `POST /v2/payments/links` (`createPaymentLink`)
   */
  async createLink(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/links",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete reusable payment link
   *
   * `DELETE /v2/payments/links/{linkId}` (`deletePaymentLink`)
   */
  async deleteLink(linkId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/payments/links/{linkId}",
      pathParams: { linkId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get reusable payment link
   *
   * `GET /v2/payments/links/{linkId}` (`getPaymentLink`)
   */
  async retrieveLink(linkId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/links/{linkId}",
      pathParams: { linkId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update reusable payment link
   *
   * `PATCH /v2/payments/links/{linkId}` (`updatePaymentLink`)
   */
  async updateLink(linkId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/payments/links/{linkId}",
      pathParams: { linkId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read an authorized historical invoice or receipt
   *
   * `GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId}` (`getPaymentLinkHistoryV2`)
   */
  async getLinkHistory(linkId: string, resourceType: string, resourceId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/links/{linkId}/history/{resourceType}/{resourceId}",
      pathParams: { linkId, resourceType, resourceId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read an existing authorized historical PDF or XML
   *
   * `GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType}` (`getPaymentLinkHistoryFileV2`)
   */
  async getLinkHistoryFile(linkId: string, resourceType: string, resourceId: string, fileType: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType}",
      pathParams: { linkId, resourceType, resourceId, fileType },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read payment-link operation
   *
   * `GET /v2/payments/links/operations/{operationId}` (`getPaymentLinkOperation`)
   */
  async retrieveLinkOperation(operationId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/links/operations/{operationId}",
      pathParams: { operationId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Register payment (you were already paid)
   *
   * `POST /v2/payments/register` (`createPaymentsRegister`)
   */
  async register(params: Record<string, unknown>, options?: RequestOptions): Promise<Payment> {
    return this.transport.request<Payment>({
      method: "POST",
      path: "/payments/register",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Register a batch of payments
   *
   * `POST /v2/payments/register/batch` (`createPaymentRegisterBatch`)
   */
  async createRegisterBatch(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payments/register/batch",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get a payment batch
   *
   * `GET /v2/payments/register/batch/{id}` (`getPaymentRegisterBatch`)
   */
  async retrieveRegisterBatch(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payments/register/batch/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List the items of a payment batch
   *
   * `GET /v2/payments/register/batch/{id}/items` (`listPaymentRegisterBatchItems`)
   */
  async listRegisterBatchItems(id: string, params?: NextListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/payments/register/batch/{id}/items",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listRegisterBatchItems` (`next` pagination).
   */
  listRegisterBatchItemsAutoPaging(id: string, params?: NextListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, NextListParams>("next", params, (nextParams) =>
      this.listRegisterBatchItems(id, nextParams, options),
    );
  }

  /**
   * Request payment (you want to get paid)
   *
   * `POST /v2/payments/request` (`createPaymentsRequest`)
   */
  async request(params: Record<string, unknown>, options?: RequestOptions): Promise<Payment> {
    return this.transport.request<Payment>({
      method: "POST",
      path: "/payments/request",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Search payments
   *
   * `GET /v2/payments/search` (`getPaymentsSearch`)
   */
  async search(params?: PageSearchParams, options?: RequestOptions): Promise<Page<Payment>> {
    return this.transport.request<Page<Payment>>({
      method: "GET",
      path: "/payments/search",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "page",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `search` (`page` pagination).
   */
  searchAutoPaging(params?: PageSearchParams, options?: RequestOptions): AutoPaginator<Payment> {
    return createAutoPaginator<Payment, PageSearchParams>("page", params, (nextParams) =>
      this.search(nextParams, options),
    );
  }

}
