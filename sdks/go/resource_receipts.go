package gigstack

import (
	"context"
	"net/http"
)

// ReceiptsResource provides access to gigstack API v2 receipts endpoints.
type ReceiptsResource struct {
	client *Client
}

// List calls GET /v2/receipts.
// List receipts.
func (r *ReceiptsResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/receipts",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/receipts (next pagination).
func (r *ReceiptsResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/receipts.
// Create receipt.
func (r *ReceiptsResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/receipts",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/receipts/{id}.
// Cancel receipt (deprecated DELETE).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *ReceiptsResource) Delete(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/receipts/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/receipts/{id}.
// Get receipt.
func (r *ReceiptsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/receipts/{id}", map[string]string{"id": id})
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

// Cancel calls POST /v2/receipts/{id}/cancel.
// Cancel receipt.
func (r *ReceiptsResource) Cancel(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/receipts/{id}/cancel", map[string]string{"id": id})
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

// Reopen calls POST /v2/receipts/{id}/reopen.
// Reopen receipt.
func (r *ReceiptsResource) Reopen(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/receipts/{id}/reopen", map[string]string{"id": id})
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

// Stamp calls POST /v2/receipts/{id}/stamp.
// Stamp receipt.
func (r *ReceiptsResource) Stamp(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/receipts/{id}/stamp", map[string]string{"id": id})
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

// CreateFromPayments calls POST /v2/receipts/from-payments.
// Create receipts for paid payments.
func (r *ReceiptsResource) CreateFromPayments(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/receipts/from-payments",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Health calls GET /v2/receipts/health.
// Health check.
func (r *ReceiptsResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/receipts/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// Search calls GET /v2/receipts/search.
// Search receipts.
func (r *ReceiptsResource) Search(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/receipts/search",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// SearchAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/receipts/search (page pagination).
func (r *ReceiptsResource) SearchAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStylePage, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.Search(pageCtx, pageParams, opts...)
	})
}
