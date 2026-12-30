/**
 * Teams resource (44 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource, splitQueryAndBody } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type FileUpload } from "../files.js";
import type { CursorListParams, HealthResponse, NextListParams, Team } from "../types/index.js";

export class TeamsResource extends Resource {
  /**
   * List teams
   *
   * `GET /v2/teams` (`listTeams`)
   */
  async list(params?: NextListParams, options?: RequestOptions): Promise<Page<Team>> {
    return this.transport.request<Page<Team>>({
      method: "GET",
      path: "/teams",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "next",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`next` pagination).
   */
  listAutoPaging(params?: NextListParams, options?: RequestOptions): AutoPaginator<Team> {
    return createAutoPaginator<Team, NextListParams>("next", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create team
   *
   * `POST /v2/teams` (`createTeams`)
   */
  async create(params: Record<string, unknown>, options?: RequestOptions): Promise<Team> {
    return this.transport.request<Team>({
      method: "POST",
      path: "/teams",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete team
   *
   * `DELETE /v2/teams/{id}` (`deleteTeamsById`)
   */
  async delete(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get team
   *
   * `GET /v2/teams/{id}` (`getTeamsById`)
   */
  async retrieve(id: string, options?: RequestOptions): Promise<Team> {
    return this.transport.request<Team>({
      method: "GET",
      path: "/teams/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update team
   *
   * `PUT /v2/teams/{id}` (`updateTeamsById`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Team> {
    return this.transport.request<Team>({
      method: "PUT",
      path: "/teams/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Add team member
   *
   * `POST /v2/teams/{id}/add-member` (`createTeamsByIdAddMember`)
   */
  async addMember(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/add-member",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List API logs
   *
   * `GET /v2/teams/{id}/api-logs` (`listApiLogs`)
   */
  async listApiLogs(id: string, params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/teams/{id}/api-logs",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listApiLogs` (`cursor` pagination).
   */
  listApiLogsAutoPaging(id: string, params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listApiLogs(id, nextParams, options),
    );
  }

  /**
   * Read one API log
   *
   * `GET /v2/teams/{id}/api-logs/{logId}` (`getApiLog`)
   */
  async retrieveApiLog(id: string, logId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/api-logs/{logId}",
      pathParams: { id, logId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Prepare a customer portal operation
   *
   * `POST /v2/teams/{id}/customer-portal-operations` (`prepareCustomerPortalOperation`)
   */
  async prepareCustomerPortalOperation(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["livemode"], ["operation_id","livemode","replaces_operation_id","client_id","email"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/customer-portal-operations",
      pathParams: { id },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel a customer portal operation
   *
   * `DELETE /v2/teams/{id}/customer-portal-operations/{operationId}` (`cancelCustomerPortalOperation`)
   */
  async cancelCustomerPortalOperation(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/customer-portal-operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get a customer portal operation
   *
   * `GET /v2/teams/{id}/customer-portal-operations/{operationId}` (`getCustomerPortalOperation`)
   */
  async retrieveCustomerPortalOperation(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/customer-portal-operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Deactivate a business (dar de baja)
   *
   * `POST /v2/teams/{id}/deactivate` (`deactivateTeam`)
   */
  async deactivate(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/deactivate",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read email template defaults
   *
   * `GET /v2/teams/{id}/email-templates` (`getTeamEmailTemplates`)
   */
  async getEmailTemplates(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/email-templates",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List team invitations
   *
   * `GET /v2/teams/{id}/invitations` (`listTeamInvitations`)
   */
  async listInvitations(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/invitations",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Invite a member
   *
   * `POST /v2/teams/{id}/invitations` (`createTeamInvitation`)
   */
  async createInvitation(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/invitations",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Revoke team invitation
   *
   * `DELETE /v2/teams/{id}/invitations/{inviteId}` (`revokeTeamInvitation`)
   */
  async revokeInvitation(id: string, inviteId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/invitations/{inviteId}",
      pathParams: { id, inviteId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get team invitation
   *
   * `GET /v2/teams/{id}/invitations/{inviteId}` (`getTeamInvitation`)
   */
  async retrieveInvitation(id: string, inviteId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/invitations/{inviteId}",
      pathParams: { id, inviteId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Resend invitation email
   *
   * `POST /v2/teams/{id}/invitations/{inviteId}/resend` (`resendTeamInvitation`)
   */
  async resendInvitation(id: string, inviteId: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/invitations/{inviteId}/resend",
      pathParams: { id, inviteId },
      body: params ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Prepare an invoice portal operation
   *
   * `POST /v2/teams/{id}/invoice-portal-operations` (`prepareInvoicePortalOperation`)
   */
  async prepareInvoicePortalOperation(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["livemode"], ["operation_id","livemode","replaces_operation_id","expiresIn","scopes"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/invoice-portal-operations",
      pathParams: { id },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Cancel an invoice portal operation
   *
   * `DELETE /v2/teams/{id}/invoice-portal-operations/{operationId}` (`cancelInvoicePortalOperation`)
   */
  async cancelInvoicePortalOperation(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/invoice-portal-operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get an invoice portal operation
   *
   * `GET /v2/teams/{id}/invoice-portal-operations/{operationId}` (`getInvoicePortalOperation`)
   */
  async retrieveInvoicePortalOperation(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/invoice-portal-operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Sign manifest document
   *
   * `POST /v2/teams/{id}/manifest/sign` (`createTeamsByIdManifestSign`)
   */
  async signManifest(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/manifest/sign",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List team members
   *
   * `GET /v2/teams/{id}/members` (`listTeamMembers`)
   */
  async listMembers(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/members",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Remove team member
   *
   * `DELETE /v2/teams/{id}/members/{memberId}` (`removeTeamMember`)
   */
  async removeMember(id: string, memberId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/members/{memberId}",
      pathParams: { id, memberId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update member role or permissions
   *
   * `PATCH /v2/teams/{id}/members/{memberId}` (`updateTeamMember`)
   */
  async updateMember(id: string, memberId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/teams/{id}/members/{memberId}",
      pathParams: { id, memberId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get team onboarding status
   *
   * `GET /v2/teams/{id}/onboarding` (`getTeamsByIdOnboarding`)
   */
  async getOnboarding(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/onboarding",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get team onboarding URL
   *
   * `GET /v2/teams/{id}/onboarding-url` (`getTeamsByIdOnboardingUrl`)
   */
  async getOnboardingUrl(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/onboarding-url",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Create a portal access token
   *
   * `POST /v2/teams/{id}/portal-access-token` (`createTeamsByIdPortalAccessToken`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async createPortalAccessToken(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/portal-access-token",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Reactivate a business
   *
   * `POST /v2/teams/{id}/reactivate` (`reactivateTeam`)
   */
  async reactivate(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/reactivate",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Remove team member (deprecated)
   *
   * `POST /v2/teams/{id}/remove-member` (`createTeamsByIdRemoveMember`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async removeMemberLegacy(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/remove-member",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upload SAT CSD certificates
   *
   * `POST /v2/teams/{id}/sat-connection` (`createTeamsByIdSatConnection`)
   */
  async connectSat(id: string, params: { cert: FileUpload | Blob | Uint8Array; key: FileUpload | Blob | Uint8Array; keyPass: string; [key: string]: unknown }, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/sat-connection",
      pathParams: { id },
      body: params,
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get team series
   *
   * `GET /v2/teams/{id}/series` (`getTeamsByIdSeries`)
   */
  async getSeries(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/series",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Create team series
   *
   * `POST /v2/teams/{id}/series` (`createTeamsByIdSeries`)
   */
  async createSeries(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/series",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update team series
   *
   * `PUT /v2/teams/{id}/series/{seriesId}` (`updateTeamsByIdSeriesBySeriesId`)
   */
  async updateSeries(id: string, seriesId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/teams/{id}/series/{seriesId}",
      pathParams: { id, seriesId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get team settings
   *
   * `GET /v2/teams/{id}/settings` (`getTeamSettings`)
   */
  async getSettings(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/settings",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update team settings
   *
   * `PUT /v2/teams/{id}/settings` (`updateTeamsByIdSettings`)
   */
  async updateSettings(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/teams/{id}/settings",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Transfer team ownership
   *
   * `POST /v2/teams/{id}/transfer-ownership` (`transferTeamOwnership`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async transferOwnership(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/transfer-ownership",
      pathParams: { id },
      body: params,
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Create vendor account
   *
   * `POST /v2/teams/{id}/vendors` (`createVendorV2`)
   */
  async createVendor(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/vendors",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read safe vendor capability status
   *
   * `GET /v2/teams/{id}/vendors/{vendorId}/onboarding-capability` (`getVendorOnboardingCapabilityV2`)
   */
  async getVendorOnboardingCapability(id: string, vendorId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/vendors/{vendorId}/onboarding-capability",
      pathParams: { id, vendorId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read vendor creation operation
   *
   * `GET /v2/teams/{id}/vendors/operations/{operationId}` (`getVendorCreationOperationV2`)
   */
  async retrieveVendorOperation(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/vendors/operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Health check
   *
   * `GET /v2/teams/health` (`teamsHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/teams/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Accept team invitation
   *
   * `POST /v2/teams/invitations/accept` (`acceptTeamInvitation`)
   */
  async acceptInvitation(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/invitations/accept",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Decline team invitation
   *
   * `POST /v2/teams/invitations/decline` (`declineTeamInvitation`)
   */
  async declineInvitation(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/invitations/decline",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List current recipient invitation inbox
   *
   * `GET /v2/teams/invitations/inbox` (`listRecipientInvitations`)
   */
  async listInboxInvitations(params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/teams/invitations/inbox",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listInboxInvitations` (`cursor` pagination).
   */
  listInboxInvitationsAutoPaging(params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listInboxInvitations(nextParams, options),
    );
  }

}
