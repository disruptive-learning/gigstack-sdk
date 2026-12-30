/**
 * Documents resource (8 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { CursorListParams, DocumentRecord } from "../types/index.js";

export class DocumentsResource extends Resource {
  /**
   * List documents
   *
   * `GET /v2/documents` (`listDocuments`)
   */
  async list(params?: CursorListParams, options?: RequestOptions): Promise<Page<DocumentRecord>> {
    return this.transport.request<Page<DocumentRecord>>({
      method: "GET",
      path: "/documents",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`cursor` pagination).
   */
  listAutoPaging(params?: CursorListParams, options?: RequestOptions): AutoPaginator<DocumentRecord> {
    return createAutoPaginator<DocumentRecord, CursorListParams>("cursor", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create document
   *
   * `POST /v2/documents` (`createDocument`)
   */
  async create(params: Record<string, unknown>, options?: RequestOptions): Promise<DocumentRecord> {
    return this.transport.request<DocumentRecord>({
      method: "POST",
      path: "/documents",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete document
   *
   * `DELETE /v2/documents/{id}` (`deleteDocument`)
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/documents/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get document
   *
   * `GET /v2/documents/{id}` (`getDocument`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<DocumentRecord> {
    return this.transport.request<DocumentRecord>({
      method: "GET",
      path: "/documents/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update document
   *
   * `PATCH /v2/documents/{id}` (`updateDocument`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<DocumentRecord> {
    return this.transport.request<DocumentRecord>({
      method: "PATCH",
      path: "/documents/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Analyze document with AI
   *
   * `POST /v2/documents/{id}/analyze` (`analyzeDocument`)
   */
  async analyze(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/documents/{id}/analyze",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Unlink document from an entity
   *
   * `DELETE /v2/documents/{id}/link` (`unlinkDocument`)
   */
  async unlink(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/documents/{id}/link",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Link document to an entity
   *
   * `POST /v2/documents/{id}/link` (`linkDocument`)
   */
  async link(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/documents/{id}/link",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
