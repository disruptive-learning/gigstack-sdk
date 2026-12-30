package gigstack

import (
	"context"
	"net/http"
)

// WebhooksResource provides access to gigstack API v2 webhooks endpoints.
type WebhooksResource struct {
	client *Client
}

// ListDeliveryLogs calls GET /v2/teams/{id}/webhook-deliveries.
// List webhook delivery logs.
func (r *WebhooksResource) ListDeliveryLogs(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/teams/{id}/webhook-deliveries", map[string]string{"id": id})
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

// ListDeliveryLogsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams/{id}/webhook-deliveries (cursor pagination).
func (r *WebhooksResource) ListDeliveryLogsAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListDeliveryLogs(pageCtx, id, pageParams, opts...)
	})
}

// RetrieveDeliveryLog calls GET /v2/teams/{id}/webhook-deliveries/{logId}.
// Read one webhook delivery log.
func (r *WebhooksResource) RetrieveDeliveryLog(ctx context.Context, id string, logID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/webhook-deliveries/{logId}", map[string]string{"id": id, "logId": logID})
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

// RetryDelivery calls POST /v2/teams/{id}/webhook-deliveries/{logId}/retry.
// Retry a stored webhook event.
func (r *WebhooksResource) RetryDelivery(ctx context.Context, id string, logID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/webhook-deliveries/{logId}/retry", map[string]string{"id": id, "logId": logID})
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

// RetrieveManualOperation calls GET /v2/teams/{id}/webhook-operations/{operationId}.
// Read a webhook operation.
func (r *WebhooksResource) RetrieveManualOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/webhook-operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// List calls GET /v2/webhooks.
// List webhooks.
func (r *WebhooksResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/webhooks",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/webhooks (cursor pagination).
func (r *WebhooksResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Create calls POST /v2/webhooks.
// Create webhook.
func (r *WebhooksResource) Create(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/webhooks",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Delete calls DELETE /v2/webhooks/{id}.
// Delete webhook.
func (r *WebhooksResource) Delete(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/webhooks/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/webhooks/{id}.
// Get webhook.
func (r *WebhooksResource) Retrieve(ctx context.Context, id string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/webhooks/{id}", map[string]string{"id": id})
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

// Update calls PUT /v2/webhooks/{id}.
// Update webhook.
func (r *WebhooksResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/webhooks/{id}", map[string]string{"id": id})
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

// ResendCurrent calls POST /v2/webhooks/{id}/resend-current.
// Send current resource state.
func (r *WebhooksResource) ResendCurrent(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/webhooks/{id}/resend-current", map[string]string{"id": id})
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

// Test calls POST /v2/webhooks/{id}/test.
// Send a test event.
func (r *WebhooksResource) Test(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/webhooks/{id}/test", map[string]string{"id": id})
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

// RetrieveConfigurationOperation calls GET /v2/webhooks/configuration-operations/{operationId}.
// Read webhook configuration operation.
func (r *WebhooksResource) RetrieveConfigurationOperation(ctx context.Context, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/webhooks/configuration-operations/{operationId}", map[string]string{"operationId": operationID})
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

// Health calls GET /v2/webhooks/health.
// Health check.
func (r *WebhooksResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/webhooks/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}
