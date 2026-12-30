/**
 * Users resource (14 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource, splitQueryAndBody } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { HealthResponse, NextListParams, User } from "../types/index.js";

export class UsersResource extends Resource {
  /**
   * List users
   *
   * `GET /v2/users` (`listUsers`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<User>> {
    return this.transport.request<Page<User>>({
      method: "GET",
      path: "/users",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<User> {
    return createAutoPaginator<User, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create user
   *
   * `POST /v2/users` (`createUsers`)
   */
  async create(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Remove a user from administered teams
   *
   * `DELETE /v2/users/{id}` (`deleteUser`)
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/users/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get user
   *
   * `GET /v2/users/{id}` (`getUsersById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<User> {
    return this.transport.request<User>({
      method: "GET",
      path: "/users/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update user
   *
   * `PUT /v2/users/{id}` (`updateUsersById`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/users/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Prepare one reset email
   *
   * `POST /v2/users/{id}/password-reset-operations` (`preparePasswordResetOperation`)
   */
  async preparePasswordReset(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["team"], ["operation_id","expected_livemode","confirm_reset_email"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/{id}/password-reset-operations",
      pathParams: { id },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel an untouched reset preparation
   *
   * `DELETE /v2/users/{id}/password-reset-operations/{operationId}` (`cancelPasswordResetOperation`)
   */
  async cancelPasswordReset(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/users/{id}/password-reset-operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read saved reset email status
   *
   * `GET /v2/users/{id}/password-reset-operations/{operationId}` (`getPasswordResetOperation`)
   */
  async retrievePasswordReset(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/{id}/password-reset-operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Request the prepared reset email
   *
   * `POST /v2/users/{id}/password-reset-operations/{operationId}/execute` (`executePasswordResetOperation`)
   */
  async executePasswordReset(id: string, operationId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["team"], []);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/{id}/password-reset-operations/{operationId}/execute",
      pathParams: { id, operationId },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Prepare privately reviewed reset recovery
   *
   * `POST /v2/users/{id}/password-reset-recoveries` (`preparePasswordResetRecovery`)
   */
  async preparePasswordResetRecovery(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["team"], ["operation_id","expected_livemode","confirm_reset_email","supersedes_operation_id"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/{id}/password-reset-recoveries",
      pathParams: { id },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read safe reset recovery status
   *
   * `GET /v2/users/{id}/password-reset-recoveries/{operationId}` (`getPasswordResetRecovery`)
   */
  async retrievePasswordResetRecovery(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/{id}/password-reset-recoveries/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Health check
   *
   * `GET /v2/users/health` (`usersHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/users/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Legacy direct login link (deprecated)
   *
   * `POST /v2/users/login-link` (`createUsersLoginLink`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async createLoginLink(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/login-link",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Retired direct password-reset email
   *
   * `POST /v2/users/reset-password/{id}` (`resetUserPassword`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async resetPasswordLegacy(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/reset-password/{id}",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

}
