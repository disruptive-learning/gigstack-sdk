package gigstack

import (
	"context"
	"net/http"
)

// AuthResource provides access to gigstack API v2 auth endpoints.
type AuthResource struct {
	client *Client
}

// Health calls GET /v2/auth/health.
// Health check.
func (r *AuthResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/auth/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// CreateSandbox calls POST /v2/auth/sandbox.
// Exchange an approved browser request for a test-only account.
func (r *AuthResource) CreateSandbox(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/auth/sandbox",
		body:        body,
		contentType: "application/json",
		auth:        "none",
		unwrapMode:  "data",
	}, opts...)
}

// ClaimSandbox calls POST /v2/auth/sandbox/claim.
// Claim a sandbox with the emailed code.
func (r *AuthResource) ClaimSandbox(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/auth/sandbox/claim",
		body:        body,
		contentType: "application/json",
		auth:        "none",
		unwrapMode:  "data",
	}, opts...)
}

// VerifySandbox calls POST /v2/auth/sandbox/verify.
// Browser verification for new agent accounts.
func (r *AuthResource) VerifySandbox(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/auth/sandbox/verify",
		body:        body,
		contentType: "application/json",
		auth:        "none",
		unwrapMode:  "data",
	}, opts...)
}
