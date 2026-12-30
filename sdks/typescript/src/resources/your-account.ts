/**
 * Your account resource (13 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import type { CursorListParams } from "../types/index.js";

export class YourAccountResource extends Resource {
  /**
   * Read your account profile
   *
   * `GET /v2/users/me` (`getSelfProfile`)
   */
  async getProfile(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update your account profile
   *
   * `PATCH /v2/users/me` (`updateSelfProfile`)
   */
  async updateProfile(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/users/me",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Select your active team or billing account
   *
   * `POST /v2/users/me/active-context` (`selectSelfActiveContext`)
   */
  async selectActiveContext(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/active-context",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List your MCP token metadata
   *
   * `GET /v2/users/me/mcp-tokens` (`listSelfMcpTokens`)
   */
  async listMcpTokens(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/mcp-tokens",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Retired: Create a personal MCP token
   *
   * `POST /v2/users/me/mcp-tokens` (`createSelfMcpToken`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async createMcpToken(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/mcp-tokens",
      body: params,
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Revoke a personal MCP token
   *
   * `DELETE /v2/users/me/mcp-tokens/{keyId}` (`revokeSelfMcpToken`)
   */
  async revokeMcpToken(keyId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/users/me/mcp-tokens/{keyId}",
      pathParams: { keyId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List your notifications
   *
   * `GET /v2/users/me/notifications` (`listSelfNotifications`)
   */
  async listNotifications(params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/users/me/notifications",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listNotifications` (`cursor` pagination).
   */
  listNotificationsAutoPaging(params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listNotifications(nextParams, options),
    );
  }

  /**
   * Dismiss a notification
   *
   * `DELETE /v2/users/me/notifications/{notificationId}` (`dismissSelfNotification`)
   */
  async dismissNotification(notificationId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/users/me/notifications/{notificationId}",
      pathParams: { notificationId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Mark one notification as read
   *
   * `POST /v2/users/me/notifications/{notificationId}/read` (`markSelfNotificationRead`)
   */
  async markNotificationRead(notificationId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/notifications/{notificationId}/read",
      pathParams: { notificationId },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Mark your notifications as read
   *
   * `POST /v2/users/me/notifications/read-all` (`markSelfNotificationsRead`)
   */
  async markAllNotificationsRead(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/notifications/read-all",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Count your unread notifications
   *
   * `GET /v2/users/me/notifications/unread-count` (`countSelfUnreadNotifications`)
   */
  async countUnreadNotifications(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/notifications/unread-count",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read your team preferences
   *
   * `GET /v2/users/me/preferences/{teamId}` (`getSelfPreferences`)
   */
  async getPreferences(teamId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/preferences/{teamId}",
      pathParams: { teamId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update your team preferences
   *
   * `PATCH /v2/users/me/preferences/{teamId}` (`updateSelfPreferences`)
   */
  async updatePreferences(teamId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/users/me/preferences/{teamId}",
      pathParams: { teamId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
