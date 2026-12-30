package gigstack

import (
	"context"
	"net/http"
)

// BrandingResource provides access to gigstack API v2 branding endpoints.
type BrandingResource struct {
	client *Client
}

// Get calls GET /v2/teams/{id}/brand.
// Read team branding.
func (r *BrandingResource) Get(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/brand", map[string]string{"id": id})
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

// Update calls PATCH /v2/teams/{id}/brand.
// Update supplied team branding fields.
func (r *BrandingResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/brand", map[string]string{"id": id})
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

// AnalyzeVoice calls POST /v2/teams/{id}/brand/analyze-voice.
// Analyze website brand voice without saving.
func (r *BrandingResource) AnalyzeVoice(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/brand/analyze-voice", map[string]string{"id": id})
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

// DeleteLogo calls DELETE /v2/teams/{id}/brand/logo.
// Remove team logo.
func (r *BrandingResource) DeleteLogo(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/brand/logo", map[string]string{"id": id})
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

// UploadLogo calls POST /v2/teams/{id}/brand/logo.
// Upload team logo.
func (r *BrandingResource) UploadLogo(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/brand/logo", map[string]string{"id": id})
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

// GetCustomerPortal calls GET /v2/teams/{id}/customer-portal.
// Read customer portal registration.
func (r *BrandingResource) GetCustomerPortal(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/customer-portal", map[string]string{"id": id})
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

// SetCustomerPortal calls PUT /v2/teams/{id}/customer-portal.
// Register or rename customer portal.
func (r *BrandingResource) SetCustomerPortal(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/customer-portal", map[string]string{"id": id})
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
