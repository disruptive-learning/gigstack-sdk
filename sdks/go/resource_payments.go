package gigstack

import (
	"context"
	"net/http"
)

// PaymentsResource provides access to gigstack API v2 payments endpoints.
type PaymentsResource struct {
	client *Client
}

// List calls GET /v2/payments.
// List payments.
func (r *PaymentsResource) List(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/payments",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/payments (next pagination).
func (r *PaymentsResource) ListAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.List(pageCtx, pageParams, opts...)
	})
}

// Delete calls DELETE /v2/payments/{id}.
// Cancel payment (deprecated DELETE).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *PaymentsResource) Delete(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/payments/{id}.
// Get payment.
func (r *PaymentsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}", map[string]string{"id": id})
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

// Update calls PUT /v2/payments/{id}.
// Update payment.
func (r *PaymentsResource) Update(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}", map[string]string{"id": id})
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

// Cancel calls POST /v2/payments/{id}/cancel.
// Cancel payment.
func (r *PaymentsResource) Cancel(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}/cancel", map[string]string{"id": id})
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

// MarkPaid calls POST /v2/payments/{id}/paid.
// Mark payment as paid.
func (r *PaymentsResource) MarkPaid(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}/paid", map[string]string{"id": id})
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

// Refund calls POST /v2/payments/{id}/refund.
// Refund payment.
func (r *PaymentsResource) Refund(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}/refund", map[string]string{"id": id})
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

// ListSupportDocuments calls GET /v2/payments/{id}/support-documents.
// List a payment's support documents.
func (r *PaymentsResource) ListSupportDocuments(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}/support-documents", map[string]string{"id": id})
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

// UploadSupportDocument calls POST /v2/payments/{id}/support-documents.
// Upload a payment support document.
func (r *PaymentsResource) UploadSupportDocument(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{id}/support-documents", map[string]string{"id": id})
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

// RetrieveReminderOperation calls GET /v2/payments/{paymentId}/reminder-operations/{operationId}.
// Get a payment reminder operation.
func (r *PaymentsResource) RetrieveReminderOperation(ctx context.Context, paymentID string, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{paymentId}/reminder-operations/{operationId}", map[string]string{"paymentId": paymentID, "operationId": operationID})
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

// ContinueReminderOperation calls POST /v2/payments/{paymentId}/reminder-operations/{operationId}/continue.
// Continue a payment reminder operation.
func (r *PaymentsResource) ContinueReminderOperation(ctx context.Context, paymentID string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{paymentId}/reminder-operations/{operationId}/continue", map[string]string{"paymentId": paymentID, "operationId": operationID})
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

// ReconcileReminderOperation calls POST /v2/payments/{paymentId}/reminder-operations/{operationId}/reconcile.
// Reconcile a payment reminder operation.
func (r *PaymentsResource) ReconcileReminderOperation(ctx context.Context, paymentID string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{paymentId}/reminder-operations/{operationId}/reconcile", map[string]string{"paymentId": paymentID, "operationId": operationID})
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

// PrepareReminderRecovery calls POST /v2/payments/{paymentId}/reminder-recoveries.
// Prepare a payment reminder recovery.
func (r *PaymentsResource) PrepareReminderRecovery(ctx context.Context, paymentID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{paymentId}/reminder-recoveries", map[string]string{"paymentId": paymentID})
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

// GetReminders calls GET /v2/payments/{paymentId}/reminders.
// Get payment reminder configuration.
func (r *PaymentsResource) GetReminders(ctx context.Context, paymentID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{paymentId}/reminders", map[string]string{"paymentId": paymentID})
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

// ReplaceReminders calls PUT /v2/payments/{paymentId}/reminders.
// Replace payment reminder configuration.
func (r *PaymentsResource) ReplaceReminders(ctx context.Context, paymentID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/{paymentId}/reminders", map[string]string{"paymentId": paymentID})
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

// Health calls GET /v2/payments/health.
// Health check.
func (r *PaymentsResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/payments/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// ListLinks calls GET /v2/payments/links.
// List reusable payment links.
func (r *PaymentsResource) ListLinks(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/payments/links",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListLinksAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/payments/links (cursor pagination).
func (r *PaymentsResource) ListLinksAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListLinks(pageCtx, pageParams, opts...)
	})
}

// CreateLink calls POST /v2/payments/links.
// Create reusable payment link.
func (r *PaymentsResource) CreateLink(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/payments/links",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// DeleteLink calls DELETE /v2/payments/links/{linkId}.
// Delete reusable payment link.
func (r *PaymentsResource) DeleteLink(ctx context.Context, linkID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/links/{linkId}", map[string]string{"linkId": linkID})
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

// RetrieveLink calls GET /v2/payments/links/{linkId}.
// Get reusable payment link.
func (r *PaymentsResource) RetrieveLink(ctx context.Context, linkID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/links/{linkId}", map[string]string{"linkId": linkID})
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

// UpdateLink calls PATCH /v2/payments/links/{linkId}.
// Update reusable payment link.
func (r *PaymentsResource) UpdateLink(ctx context.Context, linkID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/links/{linkId}", map[string]string{"linkId": linkID})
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

// GetLinkHistory calls GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId}.
// Read an authorized historical invoice or receipt.
func (r *PaymentsResource) GetLinkHistory(ctx context.Context, linkID string, resourceType string, resourceID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/links/{linkId}/history/{resourceType}/{resourceId}", map[string]string{"linkId": linkID, "resourceType": resourceType, "resourceId": resourceID})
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

// GetLinkHistoryFile calls GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType}.
// Read an existing authorized historical PDF or XML.
func (r *PaymentsResource) GetLinkHistoryFile(ctx context.Context, linkID string, resourceType string, resourceID string, fileType string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType}", map[string]string{"linkId": linkID, "resourceType": resourceType, "resourceId": resourceID, "fileType": fileType})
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

// RetrieveLinkOperation calls GET /v2/payments/links/operations/{operationId}.
// Read payment-link operation.
func (r *PaymentsResource) RetrieveLinkOperation(ctx context.Context, operationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/links/operations/{operationId}", map[string]string{"operationId": operationID})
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

// Register calls POST /v2/payments/register.
// Register payment (you were already paid).
func (r *PaymentsResource) Register(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/payments/register",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// CreateRegisterBatch calls POST /v2/payments/register/batch.
// Register a batch of payments.
func (r *PaymentsResource) CreateRegisterBatch(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/payments/register/batch",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveRegisterBatch calls GET /v2/payments/register/batch/{id}.
// Get a payment batch.
func (r *PaymentsResource) RetrieveRegisterBatch(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payments/register/batch/{id}", map[string]string{"id": id})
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

// ListRegisterBatchItems calls GET /v2/payments/register/batch/{id}/items.
// List the items of a payment batch.
func (r *PaymentsResource) ListRegisterBatchItems(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/payments/register/batch/{id}/items", map[string]string{"id": id})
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

// ListRegisterBatchItemsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/payments/register/batch/{id}/items (next pagination).
func (r *PaymentsResource) ListRegisterBatchItemsAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListRegisterBatchItems(pageCtx, id, pageParams, opts...)
	})
}

// Request calls POST /v2/payments/request.
// Request payment (you want to get paid).
func (r *PaymentsResource) Request(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/payments/request",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Search calls GET /v2/payments/search.
// Search payments.
func (r *PaymentsResource) Search(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/payments/search",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// SearchAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/payments/search (page pagination).
func (r *PaymentsResource) SearchAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStylePage, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.Search(pageCtx, pageParams, opts...)
	})
}
