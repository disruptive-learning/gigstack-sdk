/**
 * Clients resource (14 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource, splitQueryAndBody } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type FileUpload } from "../files.js";
import type { Client, ClientCreateParams, ClientUpdateParams, HealthResponse, NextListParams, PageSearchParams } from "../types/index.js";

export class ClientsResource extends Resource {
  /**
   * List clients
   *
   * `GET /v2/clients` (`listClients`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<Client>> {
    return this.transport.request<Page<Client>>({
      method: "GET",
      path: "/clients",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Client> {
    return createAutoPaginator<Client, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create client
   *
   * `POST /v2/clients` (`createClients`)
   */
  async create(params: ClientCreateParams, options?: RequestOptions): Promise<Client> {
    return this.transport.request<Client>({
      method: "POST",
      path: "/clients",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete client
   *
   * `DELETE /v2/clients/{id}` (`deleteClientsById`)
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/clients/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get client
   *
   * `GET /v2/clients/{id}` (`getClientsById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Client> {
    return this.transport.request<Client>({
      method: "GET",
      path: "/clients/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update client
   *
   * `PUT /v2/clients/{id}` (`updateClientsById`)
   */
  async update(id: string, params: ClientUpdateParams, options?: RequestOptions): Promise<Client> {
    return this.transport.request<Client>({
      method: "PUT",
      path: "/clients/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Stamp pending receipts
   *
   * `POST /v2/clients/{id}/stamp-pending-receipts` (`stampClientPendingReceipts`)
   */
  async stampPendingReceipts(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/clients/{id}/stamp-pending-receipts",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List a client's support documents
   *
   * `GET /v2/clients/{id}/support-documents` (`getClientsByIdSupportDocuments`)
   */
  async listSupportDocuments(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/clients/{id}/support-documents",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upload a client support document
   *
   * `POST /v2/clients/{id}/support-documents` (`createClientsByIdSupportDocuments`)
   */
  async uploadSupportDocument(id: string, params: { file: FileUpload | Blob | Uint8Array; documentType: string; name?: string; description?: string; [key: string]: unknown }, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/clients/{id}/support-documents",
      pathParams: { id },
      body: params,
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Validate client fiscal information
   *
   * `POST /v2/clients/{id}/validate` (`validateClientById`)
   */
  async validate(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/clients/{id}/validate",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upload CSF PDF to create or update client
   *
   * `POST /v2/clients/csf` (`createClientsCsf`)
   */
  async uploadCsf(params: { file: FileUpload | Blob | Uint8Array; client_id?: string; team?: string; [key: string]: unknown }, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["team","client_id"], ["file"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/clients/csf",
      query,
      body: body ?? {},
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get client customer portal access token
   *
   * `POST /v2/clients/customerportal` (`createClientsCustomerportal`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async createCustomerPortal(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/clients/customerportal",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Health check
   *
   * `GET /v2/clients/health` (`clientsHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/clients/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Search clients
   *
   * `GET /v2/clients/search` (`getClientsSearch`)
   */
  async search(params?: PageSearchParams, options?: RequestOptions): Promise<Page<Client>> {
    return this.transport.request<Page<Client>>({
      method: "GET",
      path: "/clients/search",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "page",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `search` (`page` pagination).
   */
  searchAutoPaging(params?: PageSearchParams, options?: RequestOptions): AutoPaginator<Client> {
    return createAutoPaginator<Client, PageSearchParams>("page", params, (nextParams) =>
      this.search(nextParams, options),
    );
  }

  /**
   * Validate client fiscal information (deprecated path)
   *
   * `POST /v2/clients/validate/{id}` (`createClientsValidateById`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async validateLegacy(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/clients/validate/{id}",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

}
