/**
 * Retentions resource (6 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type BinaryFile, extractBinaryFile } from "../files.js";
import type { NextListParams, Retention } from "../types/index.js";

export class RetentionsResource extends Resource {
  /**
   * List retentions
   *
   * `GET /v2/retentions` (`listRetentions`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<Retention>> {
    return this.transport.request<Page<Retention>>({
      method: "GET",
      path: "/retentions",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Retention> {
    return createAutoPaginator<Retention, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create retention
   *
   * `POST /v2/retentions` (`createRetentions`)
   */
  async create(params: Record<string, unknown>, options?: RequestOptions): Promise<Retention> {
    return this.transport.request<Retention>({
      method: "POST",
      path: "/retentions",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel retention (deprecated DELETE)
   *
   * `DELETE /v2/retentions/{id}` (`deleteRetentionsById`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async delete(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/retentions/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get retention
   *
   * `GET /v2/retentions/{id}` (`getRetentionsById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Retention> {
    return this.transport.request<Retention>({
      method: "GET",
      path: "/retentions/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel retention
   *
   * `POST /v2/retentions/{id}/cancel` (`cancelRetentionById`)
   */
  async cancel(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/retentions/{id}/cancel",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get retention files
   *
   * `GET /v2/retentions/{id}/files` (`getRetentionsByIdFiles`)
   */
  async getFiles(id: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/retentions/{id}/files",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Download the retention CFDI PDF as raw decoded bytes.
   */
  async downloadPdf(id: string, options?: RequestOptions): Promise<BinaryFile> {
    const res = await this.getFiles(id, { file_type: "pdf" }, options);
    return extractBinaryFile(res, `${id}.pdf`, "application/pdf", "pdf");
  }

  /**
   * Download the retention CFDI XML as raw decoded bytes.
   */
  async downloadXml(id: string, options?: RequestOptions): Promise<BinaryFile> {
    const res = await this.getFiles(id, { file_type: "xml" }, options);
    return extractBinaryFile(res, `${id}.xml`, "application/xml", "xml");
  }

}
