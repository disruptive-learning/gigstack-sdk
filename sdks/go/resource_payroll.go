package gigstack

import (
	"context"
	"net/http"
)

// PayrollResource provides access to gigstack API v2 payroll endpoints.
type PayrollResource struct {
	client *Client
}

// ListReceipts calls GET /v2/payroll/receipts.
// List payroll receipts.
func (r *PayrollResource) ListReceipts(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/payroll/receipts",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListReceiptsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/payroll/receipts (next pagination).
func (r *PayrollResource) ListReceiptsAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListReceipts(pageCtx, pageParams, opts...)
	})
}

// CreateReceipt calls POST /v2/payroll/receipts.
// Stamp payroll receipt.
func (r *PayrollResource) CreateReceipt(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/payroll/receipts",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveReceipt calls GET /v2/payroll/receipts/{id}.
// Get payroll receipt.
func (r *PayrollResource) RetrieveReceipt(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payroll/receipts/{id}", map[string]string{"id": id})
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

// GetReceiptFiles calls GET /v2/payroll/receipts/{id}/files.
// Get payroll receipt XML.
func (r *PayrollResource) GetReceiptFiles(ctx context.Context, id string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/payroll/receipts/{id}/files", map[string]string{"id": id})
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

// CalculateReceipt calls POST /v2/payroll/receipts/calculate.
// Calculate payroll receipt.
func (r *PayrollResource) CalculateReceipt(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/payroll/receipts/calculate",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}
