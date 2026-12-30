package gigstack

import (
	"context"
	"net/http"
)

// GoogleSheetsResource provides access to gigstack API v2 google sheets endpoints.
type GoogleSheetsResource struct {
	client *Client
}

// DisconnectLegacy calls DELETE /v2/sheets.
// Disconnect Google Sheets (deprecated DELETE).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *GoogleSheetsResource) DisconnectLegacy(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodDelete,
		path:       "/sheets",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetConnection calls GET /v2/sheets.
// Get Google Sheets connection status.
func (r *GoogleSheetsResource) GetConnection(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/sheets",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Connect calls POST /v2/sheets/connect.
// Connect a Google spreadsheet.
func (r *GoogleSheetsResource) Connect(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/sheets/connect",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Disconnect calls POST /v2/sheets/disconnect.
// Disconnect Google Sheets.
func (r *GoogleSheetsResource) Disconnect(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/sheets/disconnect",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Enable calls POST /v2/sheets/enable.
// Enable Google Sheets imports.
func (r *GoogleSheetsResource) Enable(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/sheets/enable",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetFields calls GET /v2/sheets/fields.
// List mappable Google Sheets fields.
func (r *GoogleSheetsResource) GetFields(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/sheets/fields",
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// RefreshHeaders calls GET /v2/sheets/headers.
// Refresh Google Sheets headers.
func (r *GoogleSheetsResource) RefreshHeaders(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/sheets/headers",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// UpdateMapping calls PUT /v2/sheets/mapping.
// Save a Google Sheets import mapping.
func (r *GoogleSheetsResource) UpdateMapping(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPut,
		path:        "/sheets/mapping",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Pause calls POST /v2/sheets/pause.
// Pause Google Sheets imports.
func (r *GoogleSheetsResource) Pause(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/sheets/pause",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Preview calls POST /v2/sheets/preview.
// Preview a Google Sheets import.
func (r *GoogleSheetsResource) Preview(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/sheets/preview",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ListRows calls GET /v2/sheets/rows.
// List the latest Google Sheets row outcomes.
func (r *GoogleSheetsResource) ListRows(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/sheets/rows",
		query:      params,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// Sync calls POST /v2/sheets/sync.
// Queue a Google Sheets sync.
func (r *GoogleSheetsResource) Sync(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/sheets/sync",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}
