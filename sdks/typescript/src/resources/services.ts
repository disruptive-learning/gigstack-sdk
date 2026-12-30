/**
 * Services resource (6 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { HealthResponse, NextListParams, Service, ServiceCreateParams } from "../types/index.js";

export class ServicesResource extends Resource {
  /**
   * List services
   *
   * `GET /v2/services` (`listServices`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<Service>> {
    return this.transport.request<Page<Service>>({
      method: "GET",
      path: "/services",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Service> {
    return createAutoPaginator<Service, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create service
   *
   * `POST /v2/services` (`createServices`)
   */
  async create(params: ServiceCreateParams, options?: RequestOptions): Promise<Service> {
    return this.transport.request<Service>({
      method: "POST",
      path: "/services",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete service
   *
   * `DELETE /v2/services/{id}` (`deleteServicesById`)
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/services/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get service
   *
   * `GET /v2/services/{id}` (`getServicesById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Service> {
    return this.transport.request<Service>({
      method: "GET",
      path: "/services/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update service
   *
   * `PUT /v2/services/{id}` (`updateServicesById`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Service> {
    return this.transport.request<Service>({
      method: "PUT",
      path: "/services/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Health check
   *
   * `GET /v2/services/health` (`servicesHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/services/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

}
