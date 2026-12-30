/**
 * Payroll resource (5 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type BinaryFile, extractBinaryFile, parseContentDispositionFilename } from "../files.js";
import type { NextListParams, PayrollReceipt } from "../types/index.js";

export class PayrollResource extends Resource {
  /**
   * List payroll receipts
   *
   * `GET /v2/payroll/receipts` (`listPayrollReceipts`)
   */
  async listReceipts(params?: NextListParams, options?: RequestOptions): Promise<Page<PayrollReceipt>> {
    return this.transport.request<Page<PayrollReceipt>>({
      method: "GET",
      path: "/payroll/receipts",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listReceipts` (`next` pagination).
   */
  listReceiptsAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<PayrollReceipt> {
    return createAutoPaginator<PayrollReceipt, NextListParams>("next", params, (nextParams) =>
      this.listReceipts(nextParams, options),
    );
  }

  /**
   * Stamp payroll receipt
   *
   * `POST /v2/payroll/receipts` (`createPayrollReceipt`)
   */
  async createReceipt(params: Record<string, unknown>, options?: RequestOptions): Promise<PayrollReceipt> {
    return this.transport.request<PayrollReceipt>({
      method: "POST",
      path: "/payroll/receipts",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get payroll receipt
   *
   * `GET /v2/payroll/receipts/{id}` (`getPayrollReceipt`)
   */
  async retrieveReceipt(id: string, options?: RequestOptions): Promise<PayrollReceipt> {
    return this.transport.request<PayrollReceipt>({
      method: "GET",
      path: "/payroll/receipts/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get payroll receipt XML
   *
   * `GET /v2/payroll/receipts/{id}/files` (`getPayrollReceiptFiles`)
   */
  async getReceiptFiles(id: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/payroll/receipts/{id}/files",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Calculate payroll receipt
   *
   * `POST /v2/payroll/receipts/calculate` (`calculatePayrollReceipt`)
   */
  async calculateReceipt(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/payroll/receipts/calculate",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Download the stamped payroll CFDI XML as raw bytes.
   * Supports both raw `application/xml` responses (`format: "raw"`, default) and base64 JSON responses (`format: "json"`).
   */
  async downloadXml(id: string, options?: RequestOptions & { format?: "raw" | "json" }): Promise<BinaryFile> {
    const format = options?.format ?? "raw";
    const query: QueryParams = { ...(options?.query ?? {}), type: "xml" };
    if (format === "raw") {
      query.format = "raw";
    }
    const raw = await this.transport.rawRequest<unknown>({
      method: "GET",
      path: "/payroll/receipts/{id}/files",
      pathParams: { id },
      query,
      team: options?.team,
      timeoutMs: options?.timeoutMs,
      maxRetries: options?.maxRetries,
      headers: options?.headers,
      signal: options?.signal,
    });
    const headerFilename = parseContentDispositionFilename(raw.headers["content-disposition"]);
    const defaultName = headerFilename ?? `${id}.xml`;
    const payload =
      typeof raw.data === "object" && raw.data !== null && "data" in raw.data ? (raw.data as Record<string, unknown>).data : raw.data;
    return extractBinaryFile(payload, defaultName, "application/xml", "xml");
  }

}
