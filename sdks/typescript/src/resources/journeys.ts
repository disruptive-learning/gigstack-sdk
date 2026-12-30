/**
 * Journeys resource (11 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { Journey, NextListParams } from "../types/index.js";

export class JourneysResource extends Resource {
  /**
   * List journeys
   *
   * `GET /v2/journeys` (`listJourneys`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<Journey>> {
    return this.transport.request<Page<Journey>>({
      method: "GET",
      path: "/journeys",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Journey> {
    return createAutoPaginator<Journey, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create a draft journey
   *
   * `POST /v2/journeys` (`createJourney`)
   */
  async create(params: Record<string, unknown>, options?: RequestOptions): Promise<Journey> {
    return this.transport.request<Journey>({
      method: "POST",
      path: "/journeys",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete a draft or archived journey
   *
   * `DELETE /v2/journeys/{id}` (`deleteJourney`)
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/journeys/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get a journey
   *
   * `GET /v2/journeys/{id}` (`getJourney`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Journey> {
    return this.transport.request<Journey>({
      method: "GET",
      path: "/journeys/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update a journey draft
   *
   * `PUT /v2/journeys/{id}` (`updateJourney`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/journeys/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Clone a journey
   *
   * `POST /v2/journeys/{id}/clone` (`cloneJourney`)
   */
  async clone(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journeys/{id}/clone",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Pause a journey
   *
   * `POST /v2/journeys/{id}/pause` (`pauseJourney`)
   */
  async pause(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journeys/{id}/pause",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Publish a journey
   *
   * `POST /v2/journeys/{id}/publish` (`publishJourney`)
   */
  async publish(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journeys/{id}/publish",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List the latest journey runs
   *
   * `GET /v2/journeys/{id}/runs` (`listJourneyRuns`)
   */
  async listRuns(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/journeys/{id}/runs",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Queue a journey dry-run
   *
   * `POST /v2/journeys/{id}/test` (`testJourney`)
   */
  async test(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journeys/{id}/test",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get the journey node catalog
   *
   * `GET /v2/journeys/catalog` (`getJourneyCatalog`)
   */
  async getCatalog(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/journeys/catalog",
      unwrapMode: "data",
      options,
    });
  }

}
