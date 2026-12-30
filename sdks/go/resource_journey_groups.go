package gigstack

import (
	"context"
	"net/http"
)

// JourneyGroupsResource provides access to gigstack API v2 journey groups endpoints.
type JourneyGroupsResource struct {
	client *Client
}

// List calls GET /v2/journey-groups.
// List journey groups.
func (r *JourneyGroupsResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/journey-groups",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/journey-groups (next pagination).
func (r *JourneyGroupsResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/journey-groups.
// Create a journey group.
func (r *JourneyGroupsResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/journey-groups",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Retrieve calls GET /v2/journey-groups/{id}.
// Get a journey group.
func (r *JourneyGroupsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journey-groups/{id}", map[string]string{"id": id})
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

// Update calls PUT /v2/journey-groups/{id}.
// Update the final membership of a journey group.
func (r *JourneyGroupsResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journey-groups/{id}", map[string]string{"id": id})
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

// Clone calls POST /v2/journey-groups/{id}/clone.
// Clone a journey group.
func (r *JourneyGroupsResource) Clone(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journey-groups/{id}/clone", map[string]string{"id": id})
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

// Pause calls POST /v2/journey-groups/{id}/pause.
// Pause journeys in a group.
func (r *JourneyGroupsResource) Pause(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journey-groups/{id}/pause", map[string]string{"id": id})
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

// Publish calls POST /v2/journey-groups/{id}/publish.
// Publish journeys in a group.
func (r *JourneyGroupsResource) Publish(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journey-groups/{id}/publish", map[string]string{"id": id})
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

// Revert calls POST /v2/journey-groups/{id}/revert.
// Revert the latest group edit.
func (r *JourneyGroupsResource) Revert(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/journey-groups/{id}/revert", map[string]string{"id": id})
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
