/**
 * Journey groups resource (8 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { JourneyGroup, NextListParams } from "../types/index.js";

export class JourneyGroupsResource extends Resource {
  /**
   * List journey groups
   *
   * `GET /v2/journey-groups` (`listJourneyGroups`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<JourneyGroup>> {
    return this.transport.request<Page<JourneyGroup>>({
      method: "GET",
      path: "/journey-groups",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<JourneyGroup> {
    return createAutoPaginator<JourneyGroup, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create a journey group
   *
   * `POST /v2/journey-groups` (`createJourneyGroup`)
   */
  async create(params: Record<string, unknown>, options?: RequestOptions): Promise<JourneyGroup> {
    return this.transport.request<JourneyGroup>({
      method: "POST",
      path: "/journey-groups",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get a journey group
   *
   * `GET /v2/journey-groups/{id}` (`getJourneyGroup`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<JourneyGroup> {
    return this.transport.request<JourneyGroup>({
      method: "GET",
      path: "/journey-groups/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update the final membership of a journey group
   *
   * `PUT /v2/journey-groups/{id}` (`updateJourneyGroup`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/journey-groups/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Clone a journey group
   *
   * `POST /v2/journey-groups/{id}/clone` (`cloneJourneyGroup`)
   */
  async clone(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journey-groups/{id}/clone",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Pause journeys in a group
   *
   * `POST /v2/journey-groups/{id}/pause` (`pauseJourneyGroup`)
   */
  async pause(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journey-groups/{id}/pause",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Publish journeys in a group
   *
   * `POST /v2/journey-groups/{id}/publish` (`publishJourneyGroup`)
   */
  async publish(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journey-groups/{id}/publish",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Revert the latest group edit
   *
   * `POST /v2/journey-groups/{id}/revert` (`revertJourneyGroup`)
   */
  async revert(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/journey-groups/{id}/revert",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
