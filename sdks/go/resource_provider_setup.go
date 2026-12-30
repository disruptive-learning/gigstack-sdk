package gigstack

import (
	"context"
	"net/http"
)

// ProviderSetupResource provides access to gigstack API v2 provider setup endpoints.
type ProviderSetupResource struct {
	client *Client
}

// CreateSession calls POST /v2/teams/{id}/integration-connection-sessions.
// Create provider browser setup session.
func (r *ProviderSetupResource) CreateSession(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integration-connection-sessions", map[string]string{"id": id})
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

// CancelSession calls DELETE /v2/teams/{id}/integration-connection-sessions/{sessionId}.
// Cancel pending provider setup.
func (r *ProviderSetupResource) CancelSession(ctx context.Context, id string, sessionID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integration-connection-sessions/{sessionId}", map[string]string{"id": id, "sessionId": sessionID})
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

// RetrieveSession calls GET /v2/teams/{id}/integration-connection-sessions/{sessionId}.
// Read provider setup outcome.
func (r *ProviderSetupResource) RetrieveSession(ctx context.Context, id string, sessionID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integration-connection-sessions/{sessionId}", map[string]string{"id": id, "sessionId": sessionID})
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

// ReconcileSession calls POST /v2/teams/{id}/integration-connection-sessions/{sessionId}/reconcile.
// Reconcile an existing provider attempt.
func (r *ProviderSetupResource) ReconcileSession(ctx context.Context, id string, sessionID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integration-connection-sessions/{sessionId}/reconcile", map[string]string{"id": id, "sessionId": sessionID})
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
