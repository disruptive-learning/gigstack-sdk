/**
 * Provider setup resource (4 operations).
 */

import type { RequestOptions } from "../http.js";
import { Resource } from "./base.js";

export class ProviderSetupResource extends Resource {
  /**
   * Create provider browser setup session
   *
   * `POST /v2/teams/{id}/integration-connection-sessions` (`integrationSetupCreate`)
   */
  async createSession(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integration-connection-sessions",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel pending provider setup
   *
   * `DELETE /v2/teams/{id}/integration-connection-sessions/{sessionId}` (`integrationSetupCancel`)
   */
  async cancelSession(id: string, sessionId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/integration-connection-sessions/{sessionId}",
      pathParams: { id, sessionId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read provider setup outcome
   *
   * `GET /v2/teams/{id}/integration-connection-sessions/{sessionId}` (`integrationSetupGet`)
   */
  async retrieveSession(id: string, sessionId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/integration-connection-sessions/{sessionId}",
      pathParams: { id, sessionId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reconcile an existing provider attempt
   *
   * `POST /v2/teams/{id}/integration-connection-sessions/{sessionId}/reconcile` (`integrationSetupReconcile`)
   */
  async reconcileSession(id: string, sessionId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/integration-connection-sessions/{sessionId}/reconcile",
      pathParams: { id, sessionId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
