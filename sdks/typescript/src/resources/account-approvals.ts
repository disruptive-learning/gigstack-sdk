/**
 * Account approvals resource (7 operations).
 */

import type { RequestOptions } from "../http.js";
import { Resource } from "./base.js";

export class AccountApprovalsResource extends Resource {
  /**
   * Prepare an account approval
   *
   * `POST /v2/users/me/account-approvals` (`prepareAccountApproval`)
   */
  async prepare(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/account-approvals",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel a pending account approval
   *
   * `DELETE /v2/users/me/account-approvals/{id}` (`cancelAccountApproval`)
   */
  async cancel(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/users/me/account-approvals/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read an account approval
   *
   * `GET /v2/users/me/account-approvals/{id}` (`getAccountApproval`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/account-approvals/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reconcile managed identity provisioning evidence
   *
   * `POST /v2/users/me/account-approvals/{id}/reconcile` (`reconcileAccountApproval`)
   */
  async reconcile(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/account-approvals/{id}/reconcile",
      pathParams: { id },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Revoke an account invitation
   *
   * `DELETE /v2/users/me/account-invitations/{id}` (`revokeAccountInvitation`)
   */
  async revokeInvitation(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/users/me/account-invitations/{id}",
      pathParams: { id },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read an account invitation
   *
   * `GET /v2/users/me/account-invitations/{id}` (`getAccountInvitation`)
   */
  async retrieveInvitation(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/users/me/account-invitations/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Resend an account invitation
   *
   * `POST /v2/users/me/account-invitations/{id}/resend` (`resendAccountInvitation`)
   */
  async resendInvitation(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/users/me/account-invitations/{id}/resend",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
