package gigstack

import (
	"context"
	"net/http"
)

// ClientsResource provides access to gigstack API v2 clients endpoints.
type ClientsResource struct {
	client *Client
}

// List calls GET /v2/clients.
// List clients.
func (r *ClientsResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/clients",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/clients (next pagination).
func (r *ClientsResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/clients.
// Create client.
func (r *ClientsResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/clients",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/clients/{id}.
// Delete client.
func (r *ClientsResource) Delete(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/clients/{id}.
// Get client.
func (r *ClientsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/{id}", map[string]string{"id": id})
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

// Update calls PUT /v2/clients/{id}.
// Update client.
func (r *ClientsResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/{id}", map[string]string{"id": id})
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

// StampPendingReceipts calls POST /v2/clients/{id}/stamp-pending-receipts.
// Stamp pending receipts.
func (r *ClientsResource) StampPendingReceipts(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/{id}/stamp-pending-receipts", map[string]string{"id": id})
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

// ListSupportDocuments calls GET /v2/clients/{id}/support-documents.
// List a client's support documents.
func (r *ClientsResource) ListSupportDocuments(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/{id}/support-documents", map[string]string{"id": id})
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

// UploadSupportDocument calls POST /v2/clients/{id}/support-documents.
// Upload a client support document.
func (r *ClientsResource) UploadSupportDocument(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/{id}/support-documents", map[string]string{"id": id})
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

// Validate calls POST /v2/clients/{id}/validate.
// Validate client fiscal information.
func (r *ClientsResource) Validate(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/{id}/validate", map[string]string{"id": id})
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

// UploadCsf calls POST /v2/clients/csf.
// Upload CSF PDF to create or update client.
func (r *ClientsResource) UploadCsf(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/clients/csf",
		body:        body,
		contentType: "multipart/form-data",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// CreateCustomerPortal calls POST /v2/clients/customerportal.
// Get client customer portal access token.
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *ClientsResource) CreateCustomerPortal(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/clients/customerportal",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Health calls GET /v2/clients/health.
// Health check.
func (r *ClientsResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/clients/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// Search calls GET /v2/clients/search.
// Search clients.
func (r *ClientsResource) Search(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/clients/search",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// SearchAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/clients/search (page pagination).
func (r *ClientsResource) SearchAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStylePage, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.Search(pageCtx, pageParams, opts...)
	})
}

// ValidateLegacy calls POST /v2/clients/validate/{id}.
// Validate client fiscal information (deprecated path).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *ClientsResource) ValidateLegacy(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/clients/validate/{id}", map[string]string{"id": id})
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
