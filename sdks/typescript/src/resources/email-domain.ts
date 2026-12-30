/**
 * Email domain resource (7 operations).
 */

import type { RequestOptions } from "../http.js";
import { Resource } from "./base.js";

export class EmailDomainResource extends Resource {
  /**
   * Remove current custom email domain
   *
   * `DELETE /v2/teams/{id}/email-domain` (`emailDomainRemove`)
   */
  async remove(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/email-domain",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read custom email domain and DNS state
   *
   * `GET /v2/teams/{id}/email-domain` (`emailDomainGet`)
   */
  async get(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/email-domain",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Set custom email domain
   *
   * `PUT /v2/teams/{id}/email-domain` (`emailDomainSet`)
   */
  async set(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/teams/{id}/email-domain",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read email-domain operation
   *
   * `GET /v2/teams/{id}/email-domain/operations/{operationId}` (`emailDomainOperationGet`)
   */
  async retrieveOperation(id: string, operationId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/email-domain/operations/{operationId}",
      pathParams: { id, operationId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reconcile email-domain operation without replay
   *
   * `POST /v2/teams/{id}/email-domain/operations/{operationId}/reconcile` (`emailDomainOperationReconcile`)
   */
  async reconcileOperation(id: string, operationId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/email-domain/operations/{operationId}/reconcile",
      pathParams: { id, operationId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Release unresolved email-domain operation
   *
   * `POST /v2/teams/{id}/email-domain/operations/{operationId}/resolve` (`emailDomainOperationResolve`)
   */
  async resolveOperation(id: string, operationId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/email-domain/operations/{operationId}/resolve",
      pathParams: { id, operationId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Validate custom email DNS
   *
   * `POST /v2/teams/{id}/email-domain/validate` (`emailDomainValidate`)
   */
  async validate(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/email-domain/validate",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
