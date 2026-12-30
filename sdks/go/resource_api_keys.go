package gigstack

import (
	"context"
	"net/http"
)

// APIKeysResource provides access to gigstack API v2 api keys endpoints.
type APIKeysResource struct {
	client *Client
}

// List calls GET /v2/api-keys.
// List API credential metadata.
func (r *APIKeysResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/api-keys",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/api-keys (cursor pagination).
func (r *APIKeysResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/api-keys.
// Retired: Create live and test API credentials.
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *APIKeysResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/api-keys",
		body:       body,
		auth:       "bearer",
		unwrapMode: "raw",
	}, opts...)
}

// Revoke calls DELETE /v2/api-keys/{keyId}.
// Revoke an API credential.
func (r *APIKeysResource) Revoke(ctx context.Context, keyID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/api-keys/{keyId}", map[string]string{"keyId": keyID})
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

// EmergencyRevoke calls POST /v2/api-keys/emergency-revoke.
// Revoke legacy team API and MCP credentials.
func (r *APIKeysResource) EmergencyRevoke(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/api-keys/emergency-revoke",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Rotate calls POST /v2/api-keys/rotate.
// Retired: Rotate live and test API credentials.
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *APIKeysResource) Rotate(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/api-keys/rotate",
		body:       body,
		auth:       "bearer",
		unwrapMode: "raw",
	}, opts...)
}

// ListScoped calls GET /v2/users/me/scoped-api-keys.
// List named and legacy key metadata.
func (r *APIKeysResource) ListScoped(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users/me/scoped-api-keys",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListScopedAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/users/me/scoped-api-keys (cursor pagination).
func (r *APIKeysResource) ListScopedAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListScoped(pageCtx, pageParams, opts...)
	})
}

// RevokeScoped calls DELETE /v2/users/me/scoped-api-keys/{keyId}.
// Revoke only one authorized key with a persisted operation UUID.
func (r *APIKeysResource) RevokeScoped(ctx context.Context, keyID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/scoped-api-keys/{keyId}", map[string]string{"keyId": keyID})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodDelete,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveScoped calls GET /v2/users/me/scoped-api-keys/{keyId}.
// Read exact safe key scope and permissions.
func (r *APIKeysResource) RetrieveScoped(ctx context.Context, keyID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/scoped-api-keys/{keyId}", map[string]string{"keyId": keyID})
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

// ListScopedAudit calls GET /v2/users/me/scoped-api-keys/{keyId}/audit.
// Read safe per-key lifecycle audit.
func (r *APIKeysResource) ListScopedAudit(ctx context.Context, keyID string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/users/me/scoped-api-keys/{keyId}/audit", map[string]string{"keyId": keyID})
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

// ListScopedAuditAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/users/me/scoped-api-keys/{keyId}/audit (cursor pagination).
func (r *APIKeysResource) ListScopedAuditAutoPaging(ctx context.Context, keyID string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListScopedAudit(pageCtx, keyID, pageParams, opts...)
	})
}

// RetrieveScopedEmergencyRevocation calls GET /v2/users/me/scoped-api-keys/emergency-revocations/{operationId}.
// Read saved owner scoped-key emergency status.
func (r *APIKeysResource) RetrieveScopedEmergencyRevocation(ctx context.Context, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/scoped-api-keys/emergency-revocations/{operationId}", map[string]string{"operationId": operationID})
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

// EmergencyRevokeScoped calls POST /v2/users/me/scoped-api-keys/emergency-revoke.
// Revoke all billing-account scoped keys with a saved operation UUID.
func (r *APIKeysResource) EmergencyRevokeScoped(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/users/me/scoped-api-keys/emergency-revoke",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetScopedPolicy calls GET /v2/users/me/scoped-api-keys/policy.
// Read eligible exact team/action/manager policy.
func (r *APIKeysResource) GetScopedPolicy(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users/me/scoped-api-keys/policy",
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}
