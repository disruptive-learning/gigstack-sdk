/**
 * Pricing resource (1 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";

export class PricingResource extends Resource {
  /**
   * Read the public price list
   *
   * `GET /v2/pricing` (`getPublicPrices`)
   */
  async get(params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/pricing",
      query: params as QueryParams | undefined,
      auth: "none",
      unwrapMode: "data",
      options,
    });
  }

}
