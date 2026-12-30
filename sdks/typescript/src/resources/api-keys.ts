/**
 * API keys resource (12 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource, splitQueryAndBody } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { CursorListParams } from "../types/index.js";

export class APIKeysResource extends Resource {
  /**
   * List API credential metadata
   *
   * `GET /v2/api-keys` (`listApiCredentials`)
   */
  async list(params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/api-keys",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`cursor` pagination).
   */
  listAutoPaging(params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Retired: Create live and test API credentials
   *
   * `POST /v2/api-keys` (`createApiCredentials`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async create(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/api-keys",
      body: params,
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Revoke an API credential
   *
   * `DELETE /v2/api-keys/{keyId}` (`revokeApiCredential`)
   */
  async revoke(keyId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/api-keys/{keyId}",
      pathParams: { keyId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Revoke legacy team API and MCP credentials
   *
   * `POST /v2/api-keys/emergency-revoke` (`emergencyRevokeApiCredentials`)
   */
  async emergencyRevoke(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/api-keys/emergency-revoke",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Retired: Rotate live and test API credentials
   *
   * `POST /v2/api-keys/rotate` (`rotateApiCredentials`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async rotate(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/api-keys/rotate",
      body: params,
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * List named and legacy key metadata
   *
   * `GET /v2/users/me/scoped-api-keys` (`listScopedApiKeys`)
   */
  async listScoped(params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/users/me/scoped-api-keys",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listScoped` (`cursor` pagination).
   */
  listScopedAutoPaging(params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listScoped(nextParams, options),
    );
  }

  /**
   * Revoke only one authorized key with a persisted operation UUID
   *
   * `DELETE /v2/users/me/scoped-api-keys/{keyId}` (`revokeScopedApiKey`)
   */
  async revokeScoped(keyId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["billing_account_id"], ["operation_id"]);
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/users/me/scoped-api-keys/{keyId}",
      pathParams: { keyId },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read exact safe key scope and permissions
   *
   * `GET /v2/users/me/scoped-api-keys/{keyId}` (`getScopedApiKey`)
   */
  async retrieveScoped(keyId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/scoped-api-keys/{keyId}",
      pathParams: { keyId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read safe per-key lifecycle audit
   *
   * `GET /v2/users/me/scoped-api-keys/{keyId}/audit` (`listScopedApiKeyAudit`)
   */
  async listScopedAudit(keyId: string, params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/users/me/scoped-api-keys/{keyId}/audit",
      pathParams: { keyId },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listScopedAudit` (`cursor` pagination).
   */
  listScopedAuditAutoPaging(keyId: string, params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listScopedAudit(keyId, nextParams, options),
    );
  }

  /**
   * Read saved owner scoped-key emergency status
   *
   * `GET /v2/users/me/scoped-api-keys/emergency-revocations/{operationId}` (`getScopedApiKeyEmergencyRevocation`)
   */
  async retrieveScopedEmergencyRevocation(operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/scoped-api-keys/emergency-revocations/{operationId}",
      pathParams: { operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Revoke all billing-account scoped keys with a saved operation UUID
   *
   * `POST /v2/users/me/scoped-api-keys/emergency-revoke` (`emergencyRevokeScopedApiKeys`)
   */
  async emergencyRevokeScoped(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["billing_account_id"], ["operation_id"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/scoped-api-keys/emergency-revoke",
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read eligible exact team/action/manager policy
   *
   * `GET /v2/users/me/scoped-api-keys/policy` (`getScopedApiKeyPolicy`)
   */
  async getScopedPolicy(params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/scoped-api-keys/policy",
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

}
