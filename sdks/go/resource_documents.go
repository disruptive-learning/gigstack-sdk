package gigstack

import (
	"context"
	"net/http"
)

// DocumentsResource provides access to gigstack API v2 documents endpoints.
type DocumentsResource struct {
	client *Client
}

// List calls GET /v2/documents.
// List documents.
func (r *DocumentsResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/documents",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/documents (cursor pagination).
func (r *DocumentsResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/documents.
// Create document.
func (r *DocumentsResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/documents",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/documents/{id}.
// Delete document.
func (r *DocumentsResource) Delete(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/documents/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/documents/{id}.
// Get document.
func (r *DocumentsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/documents/{id}", map[string]string{"id": id})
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

// Update calls PATCH /v2/documents/{id}.
// Update document.
func (r *DocumentsResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/documents/{id}", map[string]string{"id": id})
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

// Analyze calls POST /v2/documents/{id}/analyze.
// Analyze document with AI.
func (r *DocumentsResource) Analyze(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/documents/{id}/analyze", map[string]string{"id": id})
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

// Unlink calls DELETE /v2/documents/{id}/link.
// Unlink document from an entity.
func (r *DocumentsResource) Unlink(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/documents/{id}/link", map[string]string{"id": id})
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

// Link calls POST /v2/documents/{id}/link.
// Link document to an entity.
func (r *DocumentsResource) Link(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/documents/{id}/link", map[string]string{"id": id})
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
