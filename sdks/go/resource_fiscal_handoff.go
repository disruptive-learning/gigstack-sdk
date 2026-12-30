package gigstack

import (
	"context"
	"net/http"
)

// FiscalHandoffResource provides access to gigstack API v2 fiscal handoff endpoints.
type FiscalHandoffResource struct {
	client *Client
}

// GetFiscalStatus calls GET /v2/teams/{id}/fiscal-status.
// Read safe team fiscal status.
func (r *FiscalHandoffResource) GetFiscalStatus(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/fiscal-status", map[string]string{"id": id})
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

// CreateUploadSession calls POST /v2/teams/{id}/fiscal-upload-sessions.
// Create a secure fiscal upload session.
func (r *FiscalHandoffResource) CreateUploadSession(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/fiscal-upload-sessions", map[string]string{"id": id})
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

// CancelUploadSession calls DELETE /v2/teams/{id}/fiscal-upload-sessions/{sessionId}.
// Cancel a pending fiscal upload session.
func (r *FiscalHandoffResource) CancelUploadSession(ctx context.Context, id string, sessionID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/fiscal-upload-sessions/{sessionId}", map[string]string{"id": id, "sessionId": sessionID})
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

// RetrieveUploadSession calls GET /v2/teams/{id}/fiscal-upload-sessions/{sessionId}.
// Read a fiscal upload session.
func (r *FiscalHandoffResource) RetrieveUploadSession(ctx context.Context, id string, sessionID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/fiscal-upload-sessions/{sessionId}", map[string]string{"id": id, "sessionId": sessionID})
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

// ReconcileUploadSession calls POST /v2/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile.
// Reconcile a fiscal upload outcome.
func (r *FiscalHandoffResource) ReconcileUploadSession(ctx context.Context, id string, sessionID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile", map[string]string{"id": id, "sessionId": sessionID})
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
