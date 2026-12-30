package gigstack

import (
	"context"
	"net/http"
)

// SatBulkDownloadResource provides access to gigstack API v2 sat bulk download endpoints.
type SatBulkDownloadResource struct {
	client *Client
}

// Activate calls POST /v2/invoices/download/activate.
// Activate Descarga Masiva SAT.
func (r *SatBulkDownloadResource) Activate(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/invoices/download/activate",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetActivationStatus calls GET /v2/invoices/download/activate/status.
// Check activation status.
func (r *SatBulkDownloadResource) GetActivationStatus(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/download/activate/status",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// DeleteCiec calls DELETE /v2/invoices/download/ciec.
// Disconnect the CIEC.
func (r *SatBulkDownloadResource) DeleteCiec(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodDelete,
		path:       "/invoices/download/ciec",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetCiec calls GET /v2/invoices/download/ciec.
// Get the CIEC connection status.
func (r *SatBulkDownloadResource) GetCiec(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/download/ciec",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// ConnectCiec calls POST /v2/invoices/download/ciec.
// Connect with the SAT password (CIEC).
func (r *SatBulkDownloadResource) ConnectCiec(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/download/ciec",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Deactivate calls POST /v2/invoices/download/deactivate.
// Deactivate Descarga Masiva SAT.
func (r *SatBulkDownloadResource) Deactivate(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/invoices/download/deactivate",
		body:       body,
		auth:       "bearer",
		unwrapMode: "raw",
	}, opts...)
}

// GetDebug calls GET /v2/invoices/download/debug.
// Debug registration status.
func (r *SatBulkDownloadResource) GetDebug(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/download/debug",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// EnableSync calls POST /v2/invoices/download/enable-sync.
// Enable SAT sync.
func (r *SatBulkDownloadResource) EnableSync(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/invoices/download/enable-sync",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// UploadFiel calls POST /v2/invoices/download/fiel.
// Upload FIEL credentials.
func (r *SatBulkDownloadResource) UploadFiel(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/download/fiel",
		body:        body,
		contentType: "multipart/form-data",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ImportInvoices calls POST /v2/invoices/download/import.
// Download XMLs for chosen CFDIs.
func (r *SatBulkDownloadResource) ImportInvoices(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/download/import",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// RetrieveDownloadedInvoice calls GET /v2/invoices/download/invoice/{uuid}.
// Get single invoice from SAT.
func (r *SatBulkDownloadResource) RetrieveDownloadedInvoice(ctx context.Context, uuid string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/download/invoice/{uuid}", map[string]string{"uuid": uuid})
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

// ListJobs calls GET /v2/invoices/download/jobs.
// List recent preview and import jobs.
func (r *SatBulkDownloadResource) ListJobs(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/download/jobs",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RetrieveJob calls GET /v2/invoices/download/jobs/{id}.
// Get one job with per-window detail.
func (r *SatBulkDownloadResource) RetrieveJob(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/download/jobs/{id}", map[string]string{"id": id})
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

// CancelJob calls POST /v2/invoices/download/jobs/{id}/cancel.
// Stop a running job.
func (r *SatBulkDownloadResource) CancelJob(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/download/jobs/{id}/cancel", map[string]string{"id": id})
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

// RetrievePackage calls GET /v2/invoices/download/package/{package_id}.
// Download XML package.
func (r *SatBulkDownloadResource) RetrievePackage(ctx context.Context, packageID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/download/package/{package_id}", map[string]string{"package_id": packageID})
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

// ConnectFielPfx calls POST /v2/invoices/download/pfx.
// Connect FIEL credentials from a PFX file.
func (r *SatBulkDownloadResource) ConnectFielPfx(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/download/pfx",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// CreatePreview calls POST /v2/invoices/download/preview.
// Preview a range of SAT history before paying for it.
func (r *SatBulkDownloadResource) CreatePreview(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/download/preview",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetProgress calls GET /v2/invoices/download/progress.
// Get SAT history sync progress.
func (r *SatBulkDownloadResource) GetProgress(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/download/progress",
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Register calls POST /v2/invoices/download/register.
// Register business with SAT (manual).
func (r *SatBulkDownloadResource) Register(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/download/register",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// CreateRequest calls POST /v2/invoices/download/request.
// Create bulk download request.
func (r *SatBulkDownloadResource) CreateRequest(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/download/request",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetSchedule calls GET /v2/invoices/download/schedule.
// Get schedule configuration.
func (r *SatBulkDownloadResource) GetSchedule(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/download/schedule",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// UpdateSchedule calls PUT /v2/invoices/download/schedule.
// Save schedule configuration.
func (r *SatBulkDownloadResource) UpdateSchedule(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPut,
		path:        "/invoices/download/schedule",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// GetScheduleHistory calls GET /v2/invoices/download/schedule/history.
// Get download request history.
func (r *SatBulkDownloadResource) GetScheduleHistory(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/download/schedule/history",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetRequestStatus calls GET /v2/invoices/download/status/{request_id}.
// Check download request status.
func (r *SatBulkDownloadResource) GetRequestStatus(ctx context.Context, requestID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/download/status/{request_id}", map[string]string{"request_id": requestID})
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

// UpdateSyncPeriod calls PUT /v2/invoices/download/sync-period.
// Update bulk-download sync period.
func (r *SatBulkDownloadResource) UpdateSyncPeriod(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPut,
		path:       "/invoices/download/sync-period",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// ImportXml calls POST /v2/invoices/import.
// Import CFDI XMLs the team already holds.
func (r *SatBulkDownloadResource) ImportXml(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/invoices/import",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ListSatInvoices calls GET /v2/invoices/sat.
// List SAT invoices.
func (r *SatBulkDownloadResource) ListSatInvoices(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/invoices/sat",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListSatInvoicesAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/invoices/sat (starting_after pagination).
func (r *SatBulkDownloadResource) ListSatInvoicesAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleStartingAfter, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListSatInvoices(pageCtx, pageParams, opts...)
	})
}

// RetrieveSatInvoice calls GET /v2/invoices/sat/{uuid}.
// Get a SAT invoice.
func (r *SatBulkDownloadResource) RetrieveSatInvoice(ctx context.Context, uuid string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/sat/{uuid}", map[string]string{"uuid": uuid})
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

// GenerateSatPdf calls POST /v2/invoices/sat/{uuid}/pdf.
// Generate PDF for a received SAT invoice.
func (r *SatBulkDownloadResource) GenerateSatPdf(ctx context.Context, uuid string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/sat/{uuid}/pdf", map[string]string{"uuid": uuid})
	if err != nil {
		return nil, err
	}
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       path,
		body:       body,
		auth:       "bearer",
		unwrapMode: "raw",
	}, opts...)
}

// RetrySatXml calls POST /v2/invoices/sat/{uuid}/retry-xml.
// Retry XML download.
func (r *SatBulkDownloadResource) RetrySatXml(ctx context.Context, uuid string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/invoices/sat/{uuid}/retry-xml", map[string]string{"uuid": uuid})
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
