package gigstack

import (
	"context"
	"net/http"
)

// JourneysResource provides access to gigstack API v2 journeys endpoints.
type JourneysResource struct {
	client *Client
}

// List calls GET /v2/journeys.
// List journeys.
func (r *JourneysResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/journeys",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/journeys (next pagination).
func (r *JourneysResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/journeys.
// Create a draft journey.
func (r *JourneysResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/journeys",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/journeys/{id}.
// Delete a draft or archived journey.
func (r *JourneysResource) Delete(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/journeys/{id}.
// Get a journey.
func (r *JourneysResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}", map[string]string{"id": id})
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

// Update calls PUT /v2/journeys/{id}.
// Update a journey draft.
func (r *JourneysResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}", map[string]string{"id": id})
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

// Clone calls POST /v2/journeys/{id}/clone.
// Clone a journey.
func (r *JourneysResource) Clone(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}/clone", map[string]string{"id": id})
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

// Pause calls POST /v2/journeys/{id}/pause.
// Pause a journey.
func (r *JourneysResource) Pause(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}/pause", map[string]string{"id": id})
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

// Publish calls POST /v2/journeys/{id}/publish.
// Publish a journey.
func (r *JourneysResource) Publish(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}/publish", map[string]string{"id": id})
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

// ListRuns calls GET /v2/journeys/{id}/runs.
// List the latest journey runs.
func (r *JourneysResource) ListRuns(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}/runs", map[string]string{"id": id})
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

// Test calls POST /v2/journeys/{id}/test.
// Queue a journey dry-run.
func (r *JourneysResource) Test(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journeys/{id}/test", map[string]string{"id": id})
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

// GetCatalog calls GET /v2/journeys/catalog.
// Get the journey node catalog.
func (r *JourneysResource) GetCatalog(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/journeys/catalog",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}
