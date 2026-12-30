/**
 * Invoices resource (35 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type FileUpload, type BinaryFile, extractBinaryFile } from "../files.js";
import type { HealthResponse, Invoice, InvoiceDownloadUrls, InvoiceIncomeCreateParams, NextListParams, PageSearchParams } from "../types/index.js";

export class InvoicesResource extends Resource {
  /**
   * Cancel invoice (deprecated DELETE)
   *
   * `DELETE /v2/invoices/{id}` (`cancelInvoice`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async cancelLegacy(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/invoices/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Get invoice
   *
   * `GET /v2/invoices/{id}` (`getInvoiceById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Invoice> {
    return this.transport.request<Invoice>({
      method: "GET",
      path: "/invoices/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel invoice
   *
   * `POST /v2/invoices/{id}/cancel` (`cancelInvoiceById`)
   */
  async cancel(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/{id}/cancel",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Ask the client to accept a pending cancellation
   *
   * `POST /v2/invoices/{id}/cancellation/approval-request` (`createInvoicesByIdCancellationApprovalRequest`)
   */
  async requestCancellationApproval(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/{id}/cancellation/approval-request",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get invoice files
   *
   * `GET /v2/invoices/{id}/files` (`getInvoicesByIdFiles`)
   */
  async getFiles(id: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/{id}/files",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Edit an invoice's PDF notes and fields (Colombia)
   *
   * `PUT /v2/invoices/{id}/pdf-details` (`updateInvoicesByIdPdfDetails`)
   */
  async updatePdfDetails(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/invoices/{id}/pdf-details",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Resend invoice email
   *
   * `POST /v2/invoices/{id}/send` (`createInvoicesByIdSend`)
   */
  async send(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/{id}/send",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List an invoice's support documents
   *
   * `GET /v2/invoices/{id}/support-documents` (`getInvoicesByIdSupportDocuments`)
   */
  async listSupportDocuments(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/{id}/support-documents",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upload an invoice support document
   *
   * `POST /v2/invoices/{id}/support-documents` (`createInvoicesByIdSupportDocuments`)
   */
  async uploadSupportDocument(id: string, params: { file: FileUpload | Blob | Uint8Array; documentType: string; name?: string; description?: string; [key: string]: unknown }, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/{id}/support-documents",
      pathParams: { id },
      body: params,
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List draft invoices
   *
   * `GET /v2/invoices/draft` (`getInvoicesDraft`)
   */
  async listDrafts(params?: NextListParams, options?: RequestOptions): Promise<Page<Invoice>> {
    return this.transport.request<Page<Invoice>>({
      method: "GET",
      path: "/invoices/draft",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listDrafts` (`next` pagination).
   */
  listDraftsAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Invoice> {
    return createAutoPaginator<Invoice, NextListParams>("next", params, (nextParams) =>
      this.listDrafts(nextParams, options),
    );
  }

  /**
   * Create draft invoice (pre-factura)
   *
   * `POST /v2/invoices/draft` (`createInvoicesDraft`)
   */
  async createDraft(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/draft",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete draft invoice
   *
   * `DELETE /v2/invoices/draft/{id}` (`deleteInvoicesDraftById`)
   */
  async deleteDraft(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/invoices/draft/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get draft invoice
   *
   * `GET /v2/invoices/draft/{id}` (`getInvoicesDraftById`)
   */
  async retrieveDraft(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/draft/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update draft invoice
   *
   * `PUT /v2/invoices/draft/{id}` (`updateInvoicesDraftById`)
   */
  async updateDraft(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/invoices/draft/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Generate draft preview PDF (pre-factura)
   *
   * `POST /v2/invoices/draft/{id}/preview` (`createInvoicesDraftByIdPreview`)
   */
  async previewDraft(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/draft/{id}/preview",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Stamp draft invoice (finalize)
   *
   * `POST /v2/invoices/draft/{id}/stamp` (`createInvoicesDraftByIdStamp`)
   */
  async stampDraft(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/draft/{id}/stamp",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List egress invoices
   *
   * `GET /v2/invoices/egress` (`getInvoicesEgress`)
   */
  async listEgress(params?: NextListParams, options?: RequestOptions): Promise<Page<Invoice>> {
    return this.transport.request<Page<Invoice>>({
      method: "GET",
      path: "/invoices/egress",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listEgress` (`next` pagination).
   */
  listEgressAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Invoice> {
    return createAutoPaginator<Invoice, NextListParams>("next", params, (nextParams) =>
      this.listEgress(nextParams, options),
    );
  }

  /**
   * Create egress invoice
   *
   * `POST /v2/invoices/egress` (`createInvoicesEgress`)
   */
  async createEgress(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/egress",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get egress invoice
   *
   * `GET /v2/invoices/egress/{id}` (`getInvoicesEgressById`)
   */
  async retrieveEgress(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/egress/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Trigger end-of-month global invoicing
   *
   * `POST /v2/invoices/eom/run` (`runEndOfMonthInvoicing`)
   */
  async runEndOfMonth(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/eom/run",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List CFDI errors
   *
   * `GET /v2/invoices/errors` (`getInvoicesErrors`)
   */
  async listErrors(params?: PageSearchParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/invoices/errors",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "page",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listErrors` (`page` pagination).
   */
  listErrorsAutoPaging(params?: PageSearchParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, PageSearchParams>("page", params, (nextParams) =>
      this.listErrors(nextParams, options),
    );
  }

  /**
   * Health check
   *
   * `GET /v2/invoices/health` (`invoicesHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/invoices/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * List income invoices
   *
   * `GET /v2/invoices/income` (`getInvoicesIncome`)
   */
  async listIncome(params?: NextListParams, options?: RequestOptions): Promise<Page<Invoice>> {
    return this.transport.request<Page<Invoice>>({
      method: "GET",
      path: "/invoices/income",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listIncome` (`next` pagination).
   */
  listIncomeAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Invoice> {
    return createAutoPaginator<Invoice, NextListParams>("next", params, (nextParams) =>
      this.listIncome(nextParams, options),
    );
  }

  /**
   * Create income invoice
   *
   * `POST /v2/invoices/income` (`createInvoicesIncome`)
   */
  async createIncome(params: InvoiceIncomeCreateParams, options?: RequestOptions): Promise<Invoice> {
    return this.transport.request<Invoice>({
      method: "POST",
      path: "/invoices/income",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get income invoice
   *
   * `GET /v2/invoices/income/{id}` (`getInvoicesIncomeById`)
   */
  async retrieveIncome(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/income/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Create a batch of income invoices
   *
   * `POST /v2/invoices/income/batch` (`createIncomeInvoiceBatch`)
   */
  async createIncomeBatch(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/income/batch",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get an income invoice batch
   *
   * `GET /v2/invoices/income/batch/{id}` (`getIncomeInvoiceBatch`)
   */
  async retrieveIncomeBatch(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/income/batch/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List the items of an income invoice batch
   *
   * `GET /v2/invoices/income/batch/{id}/items` (`listIncomeInvoiceBatchItems`)
   */
  async listIncomeBatchItems(id: string, params?: NextListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/invoices/income/batch/{id}/items",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listIncomeBatchItems` (`next` pagination).
   */
  listIncomeBatchItemsAutoPaging(id: string, params?: NextListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, NextListParams>("next", params, (nextParams) =>
      this.listIncomeBatchItems(id, nextParams, options),
    );
  }

  /**
   * List payment complement invoices
   *
   * `GET /v2/invoices/payment` (`getInvoicesPayment`)
   */
  async listPaymentComplements(params?: NextListParams, options?: RequestOptions): Promise<Page<Invoice>> {
    return this.transport.request<Page<Invoice>>({
      method: "GET",
      path: "/invoices/payment",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listPaymentComplements` (`next` pagination).
   */
  listPaymentComplementsAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Invoice> {
    return createAutoPaginator<Invoice, NextListParams>("next", params, (nextParams) =>
      this.listPaymentComplements(nextParams, options),
    );
  }

  /**
   * Create payment complement (complemento de pago)
   *
   * `POST /v2/invoices/payment` (`createInvoicesPayment`)
   */
  async createPaymentComplement(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/payment",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get payment complement invoice
   *
   * `GET /v2/invoices/payment/{id}` (`getInvoicesPaymentById`)
   */
  async retrievePaymentComplement(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/payment/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Search invoices
   *
   * `GET /v2/invoices/search` (`getInvoicesSearch`)
   */
  async search(params?: PageSearchParams, options?: RequestOptions): Promise<Page<Invoice>> {
    return this.transport.request<Page<Invoice>>({
      method: "GET",
      path: "/invoices/search",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "page",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `search` (`page` pagination).
   */
  searchAutoPaging(params?: PageSearchParams, options?: RequestOptions): AutoPaginator<Invoice> {
    return createAutoPaginator<Invoice, PageSearchParams>("page", params, (nextParams) =>
      this.search(nextParams, options),
    );
  }

  /**
   * List transfer invoices
   *
   * `GET /v2/invoices/transfer` (`getInvoicesTransfer`)
   */
  async listTransfers(params?: NextListParams, options?: RequestOptions): Promise<Page<Invoice>> {
    return this.transport.request<Page<Invoice>>({
      method: "GET",
      path: "/invoices/transfer",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listTransfers` (`next` pagination).
   */
  listTransfersAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Invoice> {
    return createAutoPaginator<Invoice, NextListParams>("next", params, (nextParams) =>
      this.listTransfers(nextParams, options),
    );
  }

  /**
   * Create transfer invoice (Carta Porte)
   *
   * `POST /v2/invoices/transfer` (`postInvoicesTransfer`)
   */
  async createTransfer(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/transfer",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get transfer invoice
   *
   * `GET /v2/invoices/transfer/{id}` (`getInvoicesTransferById`)
   */
  async retrieveTransfer(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/transfer/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Download the stamped CFDI PDF as raw decoded bytes.
   */
  async downloadPdf(id: string, options?: RequestOptions): Promise<BinaryFile> {
    const res = await this.getFiles(id, { file_type: "pdf" }, options);
    return extractBinaryFile(res, `${id}.pdf`, "application/pdf", "pdf");
  }

  /**
   * Download the stamped CFDI XML as raw decoded bytes.
   */
  async downloadXml(id: string, options?: RequestOptions): Promise<BinaryFile> {
    const res = await this.getFiles(id, { file_type: "xml" }, options);
    return extractBinaryFile(res, `${id}.xml`, "application/xml", "xml");
  }

  /**
   * Retrieve short-lived signed download URLs for an invoice's PDF and XML files.
   */
  async getDownloadUrls(id: string, options?: RequestOptions): Promise<InvoiceDownloadUrls> {
    return (await this.getFiles(id, { delivery: "download" }, options)) as InvoiceDownloadUrls;
  }

}
