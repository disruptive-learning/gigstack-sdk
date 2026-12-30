package gigstack

import (
	"context"
	"net/http"
)

// InvoicesResource provides access to gigstack API v2 invoices endpoints.
type InvoicesResource struct {
	client *Client
}

// CancelLegacy calls DELETE /v2/invoices/{id}.
// Cancel invoice (deprecated DELETE).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *InvoicesResource) CancelLegacy(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodDelete,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "raw",
	}, opts...)
}

// Retrieve calls GET /v2/invoices/{id}.
// Get invoice.
func (r *InvoicesResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}", map[string]string{"id": id})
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

// Cancel calls POST /v2/invoices/{id}/cancel.
// Cancel invoice.
func (r *InvoicesResource) Cancel(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}/cancel", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "raw",
	}, opts...)
}

// RequestCancellationApproval calls POST /v2/invoices/{id}/cancellation/approval-request.
// Ask the client to accept a pending cancellation.
func (r *InvoicesResource) RequestCancellationApproval(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}/cancellation/approval-request", map[string]string{"id": id})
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

// GetFiles calls GET /v2/invoices/{id}/files.
// Get invoice files.
func (r *InvoicesResource) GetFiles(ctx context.Context, id string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}/files", map[string]string{"id": id})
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

// UpdatePdfDetails calls PUT /v2/invoices/{id}/pdf-details.
// Edit an invoice's PDF notes and fields (Colombia).
func (r *InvoicesResource) UpdatePdfDetails(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}/pdf-details", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPut,
		path:        path,
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "raw",
	}, opts...)
}

// Send calls POST /v2/invoices/{id}/send.
// Resend invoice email.
func (r *InvoicesResource) Send(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}/send", map[string]string{"id": id})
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

// ListSupportDocuments calls GET /v2/invoices/{id}/support-documents.
// List an invoice's support documents.
func (r *InvoicesResource) ListSupportDocuments(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}/support-documents", map[string]string{"id": id})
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

// UploadSupportDocument calls POST /v2/invoices/{id}/support-documents.
// Upload an invoice support document.
func (r *InvoicesResource) UploadSupportDocument(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/{id}/support-documents", map[string]string{"id": id})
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

// ListDrafts calls GET /v2/invoices/draft.
// List draft invoices.
func (r *InvoicesResource) ListDrafts(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/draft",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListDraftsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/draft (next pagination).
func (r *InvoicesResource) ListDraftsAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListDrafts(pageCtx, pageParams, opts...)
	})
}

// CreateDraft calls POST /v2/invoices/draft.
// Create draft invoice (pre-factura).
func (r *InvoicesResource) CreateDraft(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/draft",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// DeleteDraft calls DELETE /v2/invoices/draft/{id}.
// Delete draft invoice.
func (r *InvoicesResource) DeleteDraft(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/draft/{id}", map[string]string{"id": id})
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

// RetrieveDraft calls GET /v2/invoices/draft/{id}.
// Get draft invoice.
func (r *InvoicesResource) RetrieveDraft(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/draft/{id}", map[string]string{"id": id})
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

// UpdateDraft calls PUT /v2/invoices/draft/{id}.
// Update draft invoice.
func (r *InvoicesResource) UpdateDraft(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/draft/{id}", map[string]string{"id": id})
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

// PreviewDraft calls POST /v2/invoices/draft/{id}/preview.
// Generate draft preview PDF (pre-factura).
func (r *InvoicesResource) PreviewDraft(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/draft/{id}/preview", map[string]string{"id": id})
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

// StampDraft calls POST /v2/invoices/draft/{id}/stamp.
// Stamp draft invoice (finalize).
func (r *InvoicesResource) StampDraft(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/draft/{id}/stamp", map[string]string{"id": id})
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

// ListEgress calls GET /v2/invoices/egress.
// List egress invoices.
func (r *InvoicesResource) ListEgress(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/egress",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListEgressAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/egress (next pagination).
func (r *InvoicesResource) ListEgressAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListEgress(pageCtx, pageParams, opts...)
	})
}

// CreateEgress calls POST /v2/invoices/egress.
// Create egress invoice.
func (r *InvoicesResource) CreateEgress(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/egress",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveEgress calls GET /v2/invoices/egress/{id}.
// Get egress invoice.
func (r *InvoicesResource) RetrieveEgress(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/egress/{id}", map[string]string{"id": id})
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

// RunEndOfMonth calls POST /v2/invoices/eom/run.
// Trigger end-of-month global invoicing.
func (r *InvoicesResource) RunEndOfMonth(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/invoices/eom/run",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// ListErrors calls GET /v2/invoices/errors.
// List CFDI errors.
func (r *InvoicesResource) ListErrors(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/errors",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListErrorsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/errors (page pagination).
func (r *InvoicesResource) ListErrorsAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStylePage, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListErrors(pageCtx, pageParams, opts...)
	})
}

// Health calls GET /v2/invoices/health.
// Health check.
func (r *InvoicesResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// ListIncome calls GET /v2/invoices/income.
// List income invoices.
func (r *InvoicesResource) ListIncome(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/income",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListIncomeAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/income (next pagination).
func (r *InvoicesResource) ListIncomeAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListIncome(pageCtx, pageParams, opts...)
	})
}

// CreateIncome calls POST /v2/invoices/income.
// Create income invoice.
func (r *InvoicesResource) CreateIncome(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/income",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveIncome calls GET /v2/invoices/income/{id}.
// Get income invoice.
func (r *InvoicesResource) RetrieveIncome(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/income/{id}", map[string]string{"id": id})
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

// CreateIncomeBatch calls POST /v2/invoices/income/batch.
// Create a batch of income invoices.
func (r *InvoicesResource) CreateIncomeBatch(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/income/batch",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveIncomeBatch calls GET /v2/invoices/income/batch/{id}.
// Get an income invoice batch.
func (r *InvoicesResource) RetrieveIncomeBatch(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/income/batch/{id}", map[string]string{"id": id})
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

// ListIncomeBatchItems calls GET /v2/invoices/income/batch/{id}/items.
// List the items of an income invoice batch.
func (r *InvoicesResource) ListIncomeBatchItems(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/invoices/income/batch/{id}/items", map[string]string{"id": id})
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

// ListIncomeBatchItemsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/income/batch/{id}/items (next pagination).
func (r *InvoicesResource) ListIncomeBatchItemsAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListIncomeBatchItems(pageCtx, id, pageParams, opts...)
	})
}

// ListPaymentComplements calls GET /v2/invoices/payment.
// List payment complement invoices.
func (r *InvoicesResource) ListPaymentComplements(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/payment",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListPaymentComplementsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/payment (next pagination).
func (r *InvoicesResource) ListPaymentComplementsAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListPaymentComplements(pageCtx, pageParams, opts...)
	})
}

// CreatePaymentComplement calls POST /v2/invoices/payment.
// Create payment complement (complemento de pago).
func (r *InvoicesResource) CreatePaymentComplement(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/payment",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrievePaymentComplement calls GET /v2/invoices/payment/{id}.
// Get payment complement invoice.
func (r *InvoicesResource) RetrievePaymentComplement(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/payment/{id}", map[string]string{"id": id})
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

// Search calls GET /v2/invoices/search.
// Search invoices.
func (r *InvoicesResource) Search(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/search",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// SearchAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/search (page pagination).
func (r *InvoicesResource) SearchAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStylePage, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.Search(pageCtx, pageParams, opts...)
	})
}

// ListTransfers calls GET /v2/invoices/transfer.
// List transfer invoices.
func (r *InvoicesResource) ListTransfers(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/transfer",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListTransfersAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/transfer (next pagination).
func (r *InvoicesResource) ListTransfersAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleNext, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListTransfers(pageCtx, pageParams, opts...)
	})
}

// CreateTransfer calls POST /v2/invoices/transfer.
// Create transfer invoice (Carta Porte).
func (r *InvoicesResource) CreateTransfer(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/transfer",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveTransfer calls GET /v2/invoices/transfer/{id}.
// Get transfer invoice.
func (r *InvoicesResource) RetrieveTransfer(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/transfer/{id}", map[string]string{"id": id})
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
