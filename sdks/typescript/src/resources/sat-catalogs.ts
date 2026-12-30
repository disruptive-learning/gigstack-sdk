/**
 * SAT catalogs resource (3 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { HealthResponse, PageSearchParams, SatProductKey, SatUnitKey } from "../types/index.js";

export class SatCatalogsResource extends Resource {
  /**
   * Health check
   *
   * `GET /v2/catalogs/health` (`catalogsHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/catalogs/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Search SAT product keys
   *
   * `GET /v2/catalogs/product-keys` (`getCatalogsProductKeys`)
   */
  async searchProductKeys(params?: PageSearchParams, options?: RequestOptions): Promise<Page<SatProductKey>> {
    return this.transport.request<Page<SatProductKey>>({
      method: "GET",
      path: "/catalogs/product-keys",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "page",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `searchProductKeys` (`page` pagination).
   */
  searchProductKeysAutoPaging(params?: PageSearchParams, options?: RequestOptions): AutoPaginator<SatProductKey> {
    return createAutoPaginator<SatProductKey, PageSearchParams>("page", params, (nextParams) =>
      this.searchProductKeys(nextParams, options),
    );
  }

  /**
   * Search SAT unit keys
   *
   * `GET /v2/catalogs/unit-keys` (`getCatalogsUnitKeys`)
   */
  async searchUnitKeys(params?: PageSearchParams, options?: RequestOptions): Promise<Page<SatUnitKey>> {
    return this.transport.request<Page<SatUnitKey>>({
      method: "GET",
      path: "/catalogs/unit-keys",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "page",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `searchUnitKeys` (`page` pagination).
   */
  searchUnitKeysAutoPaging(params?: PageSearchParams, options?: RequestOptions): AutoPaginator<SatUnitKey> {
    return createAutoPaginator<SatUnitKey, PageSearchParams>("page", params, (nextParams) =>
      this.searchUnitKeys(nextParams, options),
    );
  }

}
