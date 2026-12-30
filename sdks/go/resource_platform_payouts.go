package gigstack

import (
	"context"
	"net/http"
)

// PlatformPayoutsResource provides access to gigstack API v2 platform payouts endpoints.
type PlatformPayoutsResource struct {
	client *Client
}

// CreateRun calls POST /v2/platform-payouts.
// Upload files and plan a platform payouts run.
func (r *PlatformPayoutsResource) CreateRun(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/platform-payouts",
		body:        body,
		contentType: "multipart/form-data",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveRun calls GET /v2/platform-payouts/{id}.
// Get a platform payouts run.
func (r *PlatformPayoutsResource) RetrieveRun(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/platform-payouts/{id}", map[string]string{"id": id})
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

// ConfirmRun calls POST /v2/platform-payouts/{id}/confirm.
// Confirm a platform payouts run for stamping.
func (r *PlatformPayoutsResource) ConfirmRun(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/platform-payouts/{id}/confirm", map[string]string{"id": id})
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

// ListMovements calls GET /v2/platform-payouts/{id}/movements.
// List a platform payouts run's movements.
func (r *PlatformPayoutsResource) ListMovements(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/platform-payouts/{id}/movements", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       path,
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListMovementsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/platform-payouts/{id}/movements (next pagination).
func (r *PlatformPayoutsResource) ListMovementsAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListMovements(pageCtx, id, pageParams, opts...)
	})
}

// Health calls GET /v2/platform-payouts/health.
// Health check.
func (r *PlatformPayoutsResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/platform-payouts/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}
