package gigstack

import (
	"context"
	"net/http"
)

// BillingResource provides access to gigstack API v2 billing endpoints.
type BillingResource struct {
	client *Client
}

// Checkout calls POST /v2/teams/{id}/billing/checkout.
// Start legacy account plan checkout.
func (r *BillingResource) Checkout(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/checkout", map[string]string{"id": id})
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

// ActivateFeature calls POST /v2/teams/{id}/billing/features.
// Turn a feature on for a team (pricing v3).
func (r *BillingResource) ActivateFeature(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/features", map[string]string{"id": id})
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

// DeactivateFeature calls POST /v2/teams/{id}/billing/features/deactivate.
// Turn a feature off for a team (pricing v3).
func (r *BillingResource) DeactivateFeature(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/features/deactivate", map[string]string{"id": id})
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

// GetFiscal calls GET /v2/teams/{id}/billing/fiscal.
// Read account fiscal details.
func (r *BillingResource) GetFiscal(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/fiscal", map[string]string{"id": id})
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

// UpdateFiscal calls PATCH /v2/teams/{id}/billing/fiscal.
// Update account fiscal details.
func (r *BillingResource) UpdateFiscal(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/fiscal", map[string]string{"id": id})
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

// GoLive calls POST /v2/teams/{id}/billing/go-live.
// Take a team live (pricing v3).
func (r *BillingResource) GoLive(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/go-live", map[string]string{"id": id})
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

// ListHistory calls GET /v2/teams/{id}/billing/history.
// List account billing invoices.
func (r *BillingResource) ListHistory(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/teams/{id}/billing/history", map[string]string{"id": id})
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

// ListHistoryAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams/{id}/billing/history (cursor pagination).
func (r *BillingResource) ListHistoryAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListHistory(pageCtx, id, pageParams, opts...)
	})
}

// RetrieveOperation calls GET /v2/teams/{id}/billing/operations/{operationId}.
// Read billing operation.
func (r *BillingResource) RetrieveOperation(ctx context.Context, id string, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// CancelOperation calls POST /v2/teams/{id}/billing/operations/{operationId}/cancel.
// Cancel an open account checkout.
func (r *BillingResource) CancelOperation(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/operations/{operationId}/cancel", map[string]string{"id": id, "operationId": operationID})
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

// ReconcileOperation calls POST /v2/teams/{id}/billing/operations/{operationId}/reconcile.
// Reconcile billing operation.
func (r *BillingResource) ReconcileOperation(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/operations/{operationId}/reconcile", map[string]string{"id": id, "operationId": operationID})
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

// ResolveOperation calls POST /v2/teams/{id}/billing/operations/{operationId}/resolve.
// Release uncertain billing operation.
func (r *BillingResource) ResolveOperation(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/operations/{operationId}/resolve", map[string]string{"id": id, "operationId": operationID})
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

// ListPlans calls GET /v2/teams/{id}/billing/plans.
// List eligible legacy account plans.
func (r *BillingResource) ListPlans(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/plans", map[string]string{"id": id})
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

// CreatePortalSession calls POST /v2/teams/{id}/billing/portal.
// Open account billing portal.
func (r *BillingResource) CreatePortalSession(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/portal", map[string]string{"id": id})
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

// GetPrices calls GET /v2/teams/{id}/billing/prices.
// Read Pricing v3 prices.
func (r *BillingResource) GetPrices(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/prices", map[string]string{"id": id})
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

// GetSummary calls GET /v2/teams/{id}/billing/summary.
// Read account subscription and usage.
func (r *BillingResource) GetSummary(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/summary", map[string]string{"id": id})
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

// Upgrade calls POST /v2/teams/{id}/billing/upgrade.
// Upgrade legacy account subscription.
func (r *BillingResource) Upgrade(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/billing/upgrade", map[string]string{"id": id})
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
