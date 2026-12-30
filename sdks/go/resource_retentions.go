package gigstack

import (
	"context"
	"net/http"
)

// RetentionsResource provides access to gigstack API v2 retentions endpoints.
type RetentionsResource struct {
	client *Client
}

// List calls GET /v2/retentions.
// List retentions.
func (r *RetentionsResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/retentions",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/retentions (next pagination).
func (r *RetentionsResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/retentions.
// Create retention.
func (r *RetentionsResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/retentions",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/retentions/{id}.
// Cancel retention (deprecated DELETE).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *RetentionsResource) Delete(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/retentions/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/retentions/{id}.
// Get retention.
func (r *RetentionsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/retentions/{id}", map[string]string{"id": id})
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

// Cancel calls POST /v2/retentions/{id}/cancel.
// Cancel retention.
func (r *RetentionsResource) Cancel(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/retentions/{id}/cancel", map[string]string{"id": id})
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

// GetFiles calls GET /v2/retentions/{id}/files.
// Get retention files.
func (r *RetentionsResource) GetFiles(ctx context.Context, id string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/retentions/{id}/files", map[string]string{"id": id})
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
