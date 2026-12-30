package gigstack

import (
	"context"
	"net/http"
)

// OAuth2Resource provides access to gigstack API v2 oauth 2.0 endpoints.
type OAuth2Resource struct {
	client *Client
}

// Authorize calls GET /v2/oauth2/authorize.
// Initiate OAuth 2.0 PKCE authorization consent flow.
func (r *OAuth2Resource) Authorize(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/oauth2/authorize",
		query:      params,
		auth:       "oauth2_public",
		unwrapMode: "raw",
	}, opts...)
}

// RefreshLegacy calls GET /v2/oauth2/refresh.
// Rotate refresh token via query params (legacy; prefer POST).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *OAuth2Resource) RefreshLegacy(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/oauth2/refresh",
		query:      params,
		auth:       "oauth2_public",
		unwrapMode: "raw",
	}, opts...)
}

// Refresh calls POST /v2/oauth2/refresh.
// Rotate refresh token and obtain fresh live/test access tokens.
func (r *OAuth2Resource) Refresh(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/oauth2/refresh",
		body:        body,
		contentType: "application/x-www-form-urlencoded",
		auth:        "oauth2_public",
		unwrapMode:  "raw",
	}, opts...)
}

// RevokeLegacy calls GET /v2/oauth2/revoke.
// Revoke an OAuth token via query params (legacy; prefer POST).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *OAuth2Resource) RevokeLegacy(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/oauth2/revoke",
		query:      params,
		auth:       "oauth2_public",
		unwrapMode: "raw",
	}, opts...)
}

// Revoke calls POST /v2/oauth2/revoke.
// Revoke an OAuth access or refresh token (and its paired token).
func (r *OAuth2Resource) Revoke(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/oauth2/revoke",
		body:        body,
		contentType: "application/x-www-form-urlencoded",
		auth:        "oauth2_public",
		unwrapMode:  "raw",
	}, opts...)
}

// TokenLegacy calls GET /v2/oauth2/token.
// Exchange authorization code via query params (legacy; prefer POST).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *OAuth2Resource) TokenLegacy(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/oauth2/token",
		query:      params,
		auth:       "oauth2_public",
		unwrapMode: "raw",
	}, opts...)
}

// Token calls POST /v2/oauth2/token.
// Exchange authorization code + PKCE verifier for live/test access tokens and refresh token.
func (r *OAuth2Resource) Token(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/oauth2/token",
		body:        body,
		contentType: "application/x-www-form-urlencoded",
		auth:        "oauth2_public",
		unwrapMode:  "raw",
	}, opts...)
}
