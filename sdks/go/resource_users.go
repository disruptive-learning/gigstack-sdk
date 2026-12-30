package gigstack

import (
	"context"
	"net/http"
)

// UsersResource provides access to gigstack API v2 users endpoints.
type UsersResource struct {
	client *Client
}

// List calls GET /v2/users.
// List users.
func (r *UsersResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/users (next pagination).
func (r *UsersResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/users.
// Create user.
func (r *UsersResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/users",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/users/{id}.
// Remove a user from administered teams.
func (r *UsersResource) Delete(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/users/{id}.
// Get user.
func (r *UsersResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}", map[string]string{"id": id})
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

// Update calls PUT /v2/users/{id}.
// Update user.
func (r *UsersResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}", map[string]string{"id": id})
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

// PreparePasswordReset calls POST /v2/users/{id}/password-reset-operations.
// Prepare one reset email.
func (r *UsersResource) PreparePasswordReset(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}/password-reset-operations", map[string]string{"id": id})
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

// CancelPasswordReset calls DELETE /v2/users/{id}/password-reset-operations/{operationId}.
// Cancel an untouched reset preparation.
func (r *UsersResource) CancelPasswordReset(ctx context.Context, id string, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}/password-reset-operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// RetrievePasswordReset calls GET /v2/users/{id}/password-reset-operations/{operationId}.
// Read saved reset email status.
func (r *UsersResource) RetrievePasswordReset(ctx context.Context, id string, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}/password-reset-operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// ExecutePasswordReset calls POST /v2/users/{id}/password-reset-operations/{operationId}/execute.
// Request the prepared reset email.
func (r *UsersResource) ExecutePasswordReset(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}/password-reset-operations/{operationId}/execute", map[string]string{"id": id, "operationId": operationID})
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

// PreparePasswordResetRecovery calls POST /v2/users/{id}/password-reset-recoveries.
// Prepare privately reviewed reset recovery.
func (r *UsersResource) PreparePasswordResetRecovery(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}/password-reset-recoveries", map[string]string{"id": id})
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

// RetrievePasswordResetRecovery calls GET /v2/users/{id}/password-reset-recoveries/{operationId}.
// Read safe reset recovery status.
func (r *UsersResource) RetrievePasswordResetRecovery(ctx context.Context, id string, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/{id}/password-reset-recoveries/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// Health calls GET /v2/users/health.
// Health check.
func (r *UsersResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// CreateLoginLink calls POST /v2/users/login-link.
// Legacy direct login link (deprecated).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *UsersResource) CreateLoginLink(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/users/login-link",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// ResetPasswordLegacy calls POST /v2/users/reset-password/{id}.
// Retired direct password-reset email.
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *UsersResource) ResetPasswordLegacy(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/reset-password/{id}", map[string]string{"id": id})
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
