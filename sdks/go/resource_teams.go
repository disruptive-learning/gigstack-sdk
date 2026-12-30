package gigstack

import (
	"context"
	"net/http"
)

// TeamsResource provides access to gigstack API v2 teams endpoints.
type TeamsResource struct {
	client *Client
}

// List calls GET /v2/teams.
// List teams.
func (r *TeamsResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/teams",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams (next pagination).
func (r *TeamsResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/teams.
// Create team.
func (r *TeamsResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/teams",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/teams/{id}.
// Delete team.
func (r *TeamsResource) Delete(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodDelete,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Retrieve calls GET /v2/teams/{id}.
// Get team.
func (r *TeamsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Update calls PUT /v2/teams/{id}.
// Update team.
func (r *TeamsResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPut,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// AddMember calls POST /v2/teams/{id}/add-member.
// Add team member.
func (r *TeamsResource) AddMember(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/add-member", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ListApiLogs calls GET /v2/teams/{id}/api-logs.
// List API logs.
func (r *TeamsResource) ListApiLogs(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/teams/{id}/api-logs", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListApiLogsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams/{id}/api-logs (cursor pagination).
func (r *TeamsResource) ListApiLogsAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListApiLogs(pageCtx, id, pageParams, opts...)
	})
}

// RetrieveApiLog calls GET /v2/teams/{id}/api-logs/{logId}.
// Read one API log.
func (r *TeamsResource) RetrieveApiLog(ctx context.Context, id string, logID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/api-logs/{logId}", map[string]string{"id": id, "logId": logID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// PrepareCustomerPortalOperation calls POST /v2/teams/{id}/customer-portal-operations.
// Prepare a customer portal operation.
func (r *TeamsResource) PrepareCustomerPortalOperation(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/customer-portal-operations", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// CancelCustomerPortalOperation calls DELETE /v2/teams/{id}/customer-portal-operations/{operationId}.
// Cancel a customer portal operation.
func (r *TeamsResource) CancelCustomerPortalOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/customer-portal-operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodDelete,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RetrieveCustomerPortalOperation calls GET /v2/teams/{id}/customer-portal-operations/{operationId}.
// Get a customer portal operation.
func (r *TeamsResource) RetrieveCustomerPortalOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/customer-portal-operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Deactivate calls POST /v2/teams/{id}/deactivate.
// Deactivate a business (dar de baja).
func (r *TeamsResource) Deactivate(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/deactivate", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       path,
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetEmailTemplates calls GET /v2/teams/{id}/email-templates.
// Read email template defaults.
func (r *TeamsResource) GetEmailTemplates(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-templates", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// ListInvitations calls GET /v2/teams/{id}/invitations.
// List team invitations.
func (r *TeamsResource) ListInvitations(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invitations", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// CreateInvitation calls POST /v2/teams/{id}/invitations.
// Invite a member.
func (r *TeamsResource) CreateInvitation(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invitations", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RevokeInvitation calls DELETE /v2/teams/{id}/invitations/{inviteId}.
// Revoke team invitation.
func (r *TeamsResource) RevokeInvitation(ctx context.Context, id string, inviteID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invitations/{inviteId}", map[string]string{"id": id, "inviteId": inviteID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodDelete,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RetrieveInvitation calls GET /v2/teams/{id}/invitations/{inviteId}.
// Get team invitation.
func (r *TeamsResource) RetrieveInvitation(ctx context.Context, id string, inviteID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invitations/{inviteId}", map[string]string{"id": id, "inviteId": inviteID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// ResendInvitation calls POST /v2/teams/{id}/invitations/{inviteId}/resend.
// Resend invitation email.
func (r *TeamsResource) ResendInvitation(ctx context.Context, id string, inviteID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invitations/{inviteId}/resend", map[string]string{"id": id, "inviteId": inviteID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// PrepareInvoicePortalOperation calls POST /v2/teams/{id}/invoice-portal-operations.
// Prepare an invoice portal operation.
func (r *TeamsResource) PrepareInvoicePortalOperation(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invoice-portal-operations", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// CancelInvoicePortalOperation calls DELETE /v2/teams/{id}/invoice-portal-operations/{operationId}.
// Cancel an invoice portal operation.
func (r *TeamsResource) CancelInvoicePortalOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invoice-portal-operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodDelete,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RetrieveInvoicePortalOperation calls GET /v2/teams/{id}/invoice-portal-operations/{operationId}.
// Get an invoice portal operation.
func (r *TeamsResource) RetrieveInvoicePortalOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/invoice-portal-operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// SignManifest calls POST /v2/teams/{id}/manifest/sign.
// Sign manifest document.
func (r *TeamsResource) SignManifest(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/manifest/sign", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ListMembers calls GET /v2/teams/{id}/members.
// List team members.
func (r *TeamsResource) ListMembers(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/members", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RemoveMember calls DELETE /v2/teams/{id}/members/{memberId}.
// Remove team member.
func (r *TeamsResource) RemoveMember(ctx context.Context, id string, memberID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/members/{memberId}", map[string]string{"id": id, "memberId": memberID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodDelete,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// UpdateMember calls PATCH /v2/teams/{id}/members/{memberId}.
// Update member role or permissions.
func (r *TeamsResource) UpdateMember(ctx context.Context, id string, memberID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/members/{memberId}", map[string]string{"id": id, "memberId": memberID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPatch,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetOnboarding calls GET /v2/teams/{id}/onboarding.
// Get team onboarding status.
func (r *TeamsResource) GetOnboarding(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/onboarding", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetOnboardingUrl calls GET /v2/teams/{id}/onboarding-url.
// Get team onboarding URL.
func (r *TeamsResource) GetOnboardingUrl(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/onboarding-url", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// CreatePortalAccessToken calls POST /v2/teams/{id}/portal-access-token.
// Create a portal access token.
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *TeamsResource) CreatePortalAccessToken(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/portal-access-token", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       path,
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Reactivate calls POST /v2/teams/{id}/reactivate.
// Reactivate a business.
func (r *TeamsResource) Reactivate(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/reactivate", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       path,
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RemoveMemberLegacy calls POST /v2/teams/{id}/remove-member.
// Remove team member (deprecated).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *TeamsResource) RemoveMemberLegacy(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/remove-member", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ConnectSat calls POST /v2/teams/{id}/sat-connection.
// Upload SAT CSD certificates.
func (r *TeamsResource) ConnectSat(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/sat-connection", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "multipart/form-data",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetSeries calls GET /v2/teams/{id}/series.
// Get team series.
func (r *TeamsResource) GetSeries(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/series", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// CreateSeries calls POST /v2/teams/{id}/series.
// Create team series.
func (r *TeamsResource) CreateSeries(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/series", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// UpdateSeries calls PUT /v2/teams/{id}/series/{seriesId}.
// Update team series.
func (r *TeamsResource) UpdateSeries(ctx context.Context, id string, seriesID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/series/{seriesId}", map[string]string{"id": id, "seriesId": seriesID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPut,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetSettings calls GET /v2/teams/{id}/settings.
// Get team settings.
func (r *TeamsResource) GetSettings(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/settings", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// UpdateSettings calls PUT /v2/teams/{id}/settings.
// Update team settings.
func (r *TeamsResource) UpdateSettings(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/settings", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPut,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// TransferOwnership calls POST /v2/teams/{id}/transfer-ownership.
// Transfer team ownership.
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *TeamsResource) TransferOwnership(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/transfer-ownership", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       path,
		body:       body,
		auth:       "bearer",
		unwrapMode: "raw",
	}, opts...)
}

// CreateVendor calls POST /v2/teams/{id}/vendors.
// Create vendor account.
func (r *TeamsResource) CreateVendor(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/vendors", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetVendorOnboardingCapability calls GET /v2/teams/{id}/vendors/{vendorId}/onboarding-capability.
// Read safe vendor capability status.
func (r *TeamsResource) GetVendorOnboardingCapability(ctx context.Context, id string, vendorID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/vendors/{vendorId}/onboarding-capability", map[string]string{"id": id, "vendorId": vendorID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RetrieveVendorOperation calls GET /v2/teams/{id}/vendors/operations/{operationId}.
// Read vendor creation operation.
func (r *TeamsResource) RetrieveVendorOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/vendors/operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Health calls GET /v2/teams/health.
// Health check.
func (r *TeamsResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/teams/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// AcceptInvitation calls POST /v2/teams/invitations/accept.
// Accept team invitation.
func (r *TeamsResource) AcceptInvitation(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/teams/invitations/accept",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// DeclineInvitation calls POST /v2/teams/invitations/decline.
// Decline team invitation.
func (r *TeamsResource) DeclineInvitation(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/teams/invitations/decline",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ListInboxInvitations calls GET /v2/teams/invitations/inbox.
// List current recipient invitation inbox.
func (r *TeamsResource) ListInboxInvitations(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/teams/invitations/inbox",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListInboxInvitationsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams/invitations/inbox (cursor pagination).
func (r *TeamsResource) ListInboxInvitationsAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListInboxInvitations(pageCtx, pageParams, opts...)
	})
}
