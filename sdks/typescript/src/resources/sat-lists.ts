/**
 * SAT lists resource (3 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";

export class SatListsResource extends Resource {
  /**
   * List SAT lists and sync status
   *
   * `GET /v2/sat-lists` (`listSatLists`)
   */
  async list(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/sat-lists",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Consult the SAT "Opinión del Cumplimiento" (32-D) for an RFC
   *
   * `GET /v2/sat-lists/32d/{rfc}` (`getSatOpinion32dByRfc`)
   */
  async getOpinion32d(rfc: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/sat-lists/32d/{rfc}",
      pathParams: { rfc },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Check an RFC against the SAT lists
   *
   * `GET /v2/sat-lists/check/{rfc}` (`getSatListsCheckByRfc`)
   */
  async checkRfc(rfc: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/sat-lists/check/{rfc}",
      pathParams: { rfc },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

}
