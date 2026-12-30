/**
 * Fiscal handoff resource (5 operations).
 */

import type { RequestOptions } from "../http.js";
import { Resource } from "./base.js";

export class FiscalHandoffResource extends Resource {
  /**
   * Read safe team fiscal status
   *
   * `GET /v2/teams/{id}/fiscal-status` (`getTeamFiscalStatus`)
   */
  async getFiscalStatus(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/fiscal-status",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Create a secure fiscal upload session
   *
   * `POST /v2/teams/{id}/fiscal-upload-sessions` (`createFiscalUploadSession`)
   */
  async createUploadSession(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/fiscal-upload-sessions",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel a pending fiscal upload session
   *
   * `DELETE /v2/teams/{id}/fiscal-upload-sessions/{sessionId}` (`cancelFiscalUploadSession`)
   */
  async cancelUploadSession(id: string, sessionId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/fiscal-upload-sessions/{sessionId}",
      pathParams: { id, sessionId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read a fiscal upload session
   *
   * `GET /v2/teams/{id}/fiscal-upload-sessions/{sessionId}` (`getFiscalUploadSession`)
   */
  async retrieveUploadSession(id: string, sessionId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/fiscal-upload-sessions/{sessionId}",
      pathParams: { id, sessionId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reconcile a fiscal upload outcome
   *
   * `POST /v2/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile` (`reconcileFiscalUploadSession`)
   */
  async reconcileUploadSession(id: string, sessionId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile",
      pathParams: { id, sessionId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
