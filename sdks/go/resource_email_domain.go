package gigstack

import (
	"context"
	"net/http"
)

// EmailDomainResource provides access to gigstack API v2 email domain endpoints.
type EmailDomainResource struct {
	client *Client
}

// Remove calls DELETE /v2/teams/{id}/email-domain.
// Remove current custom email domain.
func (r *EmailDomainResource) Remove(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-domain", map[string]string{"id": id})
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

// Get calls GET /v2/teams/{id}/email-domain.
// Read custom email domain and DNS state.
func (r *EmailDomainResource) Get(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-domain", map[string]string{"id": id})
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

// Set calls PUT /v2/teams/{id}/email-domain.
// Set custom email domain.
func (r *EmailDomainResource) Set(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-domain", map[string]string{"id": id})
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

// RetrieveOperation calls GET /v2/teams/{id}/email-domain/operations/{operationId}.
// Read email-domain operation.
func (r *EmailDomainResource) RetrieveOperation(ctx context.Context, id string, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-domain/operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// ReconcileOperation calls POST /v2/teams/{id}/email-domain/operations/{operationId}/reconcile.
// Reconcile email-domain operation without replay.
func (r *EmailDomainResource) ReconcileOperation(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-domain/operations/{operationId}/reconcile", map[string]string{"id": id, "operationId": operationID})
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

// ResolveOperation calls POST /v2/teams/{id}/email-domain/operations/{operationId}/resolve.
// Release unresolved email-domain operation.
func (r *EmailDomainResource) ResolveOperation(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-domain/operations/{operationId}/resolve", map[string]string{"id": id, "operationId": operationID})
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

// Validate calls POST /v2/teams/{id}/email-domain/validate.
// Validate custom email DNS.
func (r *EmailDomainResource) Validate(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/email-domain/validate", map[string]string{"id": id})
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
