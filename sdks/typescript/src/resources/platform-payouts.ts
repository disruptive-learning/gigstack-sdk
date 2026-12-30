/**
 * Platform payouts resource (5 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type FileUpload } from "../files.js";
import type { HealthResponse, NextListParams, PlatformPayoutRun } from "../types/index.js";

export class PlatformPayoutsResource extends Resource {
  /**
   * Upload files and plan a platform payouts run
   *
   * `POST /v2/platform-payouts` (`createPlatformPayoutRun`)
   */
  async createRun(params: { movements_file: FileUpload | Blob | Uint8Array; commissions_file: FileUpload | Blob | Uint8Array; [key: string]: unknown }, options?: RequestOptions): Promise<PlatformPayoutRun> {
    return this.transport.request<PlatformPayoutRun>({
      method: "POST",
      path: "/platform-payouts",
      body: params,
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get a platform payouts run
   *
   * `GET /v2/platform-payouts/{id}` (`getPlatformPayoutRun`)
   */
  async retrieveRun(id: string, options?: RequestOptions): Promise<PlatformPayoutRun> {
    return this.transport.request<PlatformPayoutRun>({
      method: "GET",
      path: "/platform-payouts/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Confirm a platform payouts run for stamping
   *
   * `POST /v2/platform-payouts/{id}/confirm` (`confirmPlatformPayoutRun`)
   */
  async confirmRun(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/platform-payouts/{id}/confirm",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List a platform payouts run's movements
   *
   * `GET /v2/platform-payouts/{id}/movements` (`listPlatformPayoutMovements`)
   */
  async listMovements(id: string, params?: NextListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/platform-payouts/{id}/movements",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listMovements` (`next` pagination).
   */
  listMovementsAutoPaging(id: string, params?: NextListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, NextListParams>("next", params, (nextParams) =>
      this.listMovements(id, nextParams, options),
    );
  }

  /**
   * Health check
   *
   * `GET /v2/platform-payouts/health` (`platformPayoutsHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/platform-payouts/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

}
