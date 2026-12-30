package gigstack

import (
	"context"
	"net/http"
)

// IntegrationsResource provides access to gigstack API v2 integrations endpoints.
type IntegrationsResource struct {
	client *Client
}

// Retrieve calls GET /v2/teams/{id}/integrations/{provider}.
// Read stored integration settings.
func (r *IntegrationsResource) Retrieve(ctx context.Context, id string, provider string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/{provider}", map[string]string{"id": id, "provider": provider})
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

// UpdateSettings calls PATCH /v2/teams/{id}/integrations/{provider}/settings.
// Update provider settings.
func (r *IntegrationsResource) UpdateSettings(ctx context.Context, id string, provider string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/{provider}/settings", map[string]string{"id": id, "provider": provider})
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

// ListAirtableBases calls GET /v2/teams/{id}/integrations/airtable/bases.
// List Airtable bases.
func (r *IntegrationsResource) ListAirtableBases(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/bases", map[string]string{"id": id})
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

// ListAirtableBasesAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams/{id}/integrations/airtable/bases (cursor pagination).
func (r *IntegrationsResource) ListAirtableBasesAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListAirtableBases(pageCtx, id, pageParams, opts...)
	})
}

// ListAirtableTables calls GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/tables.
// List Airtable tables and fields.
func (r *IntegrationsResource) ListAirtableTables(ctx context.Context, id string, baseID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/bases/{baseId}/tables", map[string]string{"id": id, "baseId": baseID})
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

// ListAirtableRemoteWebhooks calls GET /v2/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote.
// Inspect remote Airtable webhooks.
func (r *IntegrationsResource) ListAirtableRemoteWebhooks(ctx context.Context, id string, baseID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/bases/{baseId}/webhooks/remote", map[string]string{"id": id, "baseId": baseID})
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

// DisconnectAirtable calls POST /v2/teams/{id}/integrations/airtable/disconnect.
// Disconnect Airtable imports across modes.
func (r *IntegrationsResource) DisconnectAirtable(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/disconnect", map[string]string{"id": id})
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

// RetrieveAirtableOperation calls GET /v2/teams/{id}/integrations/airtable/operations/{operationId}.
// Read an Airtable operation.
func (r *IntegrationsResource) RetrieveAirtableOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// RetrieveAirtableOperationAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams/{id}/integrations/airtable/operations/{operationId} (cursor pagination).
func (r *IntegrationsResource) RetrieveAirtableOperationAutoPaging(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.RetrieveAirtableOperation(pageCtx, id, operationID, pageParams, opts...)
	})
}

// ReconcileAirtableOperation calls POST /v2/teams/{id}/integrations/airtable/operations/{operationId}/reconcile.
// Reconcile Airtable without replaying writes.
func (r *IntegrationsResource) ReconcileAirtableOperation(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/operations/{operationId}/reconcile", map[string]string{"id": id, "operationId": operationID})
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

// ListAirtableWebhooks calls GET /v2/teams/{id}/integrations/airtable/webhooks.
// List Airtable import mappings.
func (r *IntegrationsResource) ListAirtableWebhooks(ctx context.Context, id string, params Params, opts ...RequestOption) (*Page[Object], error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/webhooks", map[string]string{"id": id})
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

// ListAirtableWebhooksAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/teams/{id}/integrations/airtable/webhooks (cursor pagination).
func (r *IntegrationsResource) ListAirtableWebhooksAutoPaging(ctx context.Context, id string, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListAirtableWebhooks(pageCtx, id, pageParams, opts...)
	})
}

// RegisterAirtableWebhook calls POST /v2/teams/{id}/integrations/airtable/webhooks.
// Register an Airtable import mapping.
func (r *IntegrationsResource) RegisterAirtableWebhook(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/webhooks", map[string]string{"id": id})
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

// UnregisterAirtableWebhook calls DELETE /v2/teams/{id}/integrations/airtable/webhooks/{webhookId}.
// Remove an Airtable import mapping.
func (r *IntegrationsResource) UnregisterAirtableWebhook(ctx context.Context, id string, webhookID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/airtable/webhooks/{webhookId}", map[string]string{"id": id, "webhookId": webhookID})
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

// ListCatalog calls GET /v2/teams/{id}/integrations/catalog.
// List account integration capabilities.
func (r *IntegrationsResource) ListCatalog(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/catalog", map[string]string{"id": id})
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

// DisconnectNetsuiteLegacy calls DELETE /v2/teams/{id}/integrations/netsuite/connection.
// Disconnect NetSuite (deprecated DELETE).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *IntegrationsResource) DisconnectNetsuiteLegacy(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/connection", map[string]string{"id": id})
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

// DisconnectNetsuite calls POST /v2/teams/{id}/integrations/netsuite/disconnect.
// Disconnect NetSuite.
func (r *IntegrationsResource) DisconnectNetsuite(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/disconnect", map[string]string{"id": id})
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

// ResyncNetsuiteInvoice calls POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync.
// Resync an invoice to NetSuite.
func (r *IntegrationsResource) ResyncNetsuiteInvoice(ctx context.Context, id string, invoiceID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/invoices/{invoiceId}/resync", map[string]string{"id": id, "invoiceId": invoiceID})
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

// GetNetsuiteInvoiceSyncStatus calls GET /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync.
// Get an invoice NetSuite sync status.
func (r *IntegrationsResource) GetNetsuiteInvoiceSyncStatus(ctx context.Context, id string, invoiceID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync", map[string]string{"id": id, "invoiceId": invoiceID})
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

// SyncNetsuiteInvoice calls POST /v2/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync.
// Sync an invoice to NetSuite.
func (r *IntegrationsResource) SyncNetsuiteInvoice(ctx context.Context, id string, invoiceID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/invoices/{invoiceId}/sync", map[string]string{"id": id, "invoiceId": invoiceID})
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

// GetNetsuiteItemsConfig calls GET /v2/teams/{id}/integrations/netsuite/items.
// Get NetSuite item settings.
func (r *IntegrationsResource) GetNetsuiteItemsConfig(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/items", map[string]string{"id": id})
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

// PreviewNetsuiteItems calls POST /v2/teams/{id}/integrations/netsuite/items/preview.
// Preview a NetSuite item rule.
func (r *IntegrationsResource) PreviewNetsuiteItems(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/items/preview", map[string]string{"id": id})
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

// UpsertNetsuiteItemsRule calls POST /v2/teams/{id}/integrations/netsuite/items/rules.
// Save a NetSuite item rule.
func (r *IntegrationsResource) UpsertNetsuiteItemsRule(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/items/rules", map[string]string{"id": id})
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

// PingNetsuite calls POST /v2/teams/{id}/integrations/netsuite/ping.
// Test the NetSuite connection.
func (r *IntegrationsResource) PingNetsuite(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/ping", map[string]string{"id": id})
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

// GetNetsuiteStatus calls GET /v2/teams/{id}/integrations/netsuite/status.
// Get NetSuite connection status.
func (r *IntegrationsResource) GetNetsuiteStatus(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/status", map[string]string{"id": id})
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

// ListNetsuiteSyncs calls GET /v2/teams/{id}/integrations/netsuite/syncs.
// List NetSuite syncs.
func (r *IntegrationsResource) ListNetsuiteSyncs(ctx context.Context, id string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/netsuite/syncs", map[string]string{"id": id})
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

// UnlinkShopifyApp calls DELETE /v2/teams/{id}/integrations/shopify-app.
// Disconnect the Shopify app.
func (r *IntegrationsResource) UnlinkShopifyApp(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/shopify-app", map[string]string{"id": id})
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

// LinkShopifyApp calls PUT /v2/teams/{id}/integrations/shopify-app.
// Link the Shopify app to a team.
func (r *IntegrationsResource) LinkShopifyApp(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/shopify-app", map[string]string{"id": id})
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

// GetStripeConnection calls GET /v2/teams/{id}/integrations/stripe/connection.
// Read Stripe connection.
func (r *IntegrationsResource) GetStripeConnection(ctx context.Context, id string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/stripe/connection", map[string]string{"id": id})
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

// PrepareStripeConnection calls POST /v2/teams/{id}/integrations/stripe/connection-sessions.
// Prepare Stripe connection.
func (r *IntegrationsResource) PrepareStripeConnection(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/stripe/connection-sessions", map[string]string{"id": id})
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

// CancelStripeConnection calls POST /v2/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel.
// Cancel untouched Stripe setup.
func (r *IntegrationsResource) CancelStripeConnection(ctx context.Context, id string, operationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/stripe/connection-sessions/{operationId}/cancel", map[string]string{"id": id, "operationId": operationID})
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

// DisconnectStripe calls POST /v2/teams/{id}/integrations/stripe/disconnect.
// Remove local Stripe credentials.
func (r *IntegrationsResource) DisconnectStripe(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/stripe/disconnect", map[string]string{"id": id})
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

// RetrieveStripeOperation calls GET /v2/teams/{id}/integrations/stripe/operations/{operationId}.
// Read saved Stripe operation.
func (r *IntegrationsResource) RetrieveStripeOperation(ctx context.Context, id string, operationID string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/stripe/operations/{operationId}", map[string]string{"id": id, "operationId": operationID})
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

// CreateStripeStandardAccount calls POST /v2/teams/{id}/integrations/stripe/standard-accounts.
// Create a Standard Stripe account.
func (r *IntegrationsResource) CreateStripeStandardAccount(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/stripe/standard-accounts", map[string]string{"id": id})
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

// RefreshStripeStandardAccount calls POST /v2/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh.
// Refresh Standard Stripe account activation.
func (r *IntegrationsResource) RefreshStripeStandardAccount(ctx context.Context, id string, accountID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/stripe/standard-accounts/{accountId}/refresh", map[string]string{"id": id, "accountId": accountID})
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

// DisconnectZettleLegacy calls DELETE /v2/teams/{id}/integrations/zettle/connection.
// Disconnect Zettle (deprecated DELETE).
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *IntegrationsResource) DisconnectZettleLegacy(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/zettle/connection", map[string]string{"id": id})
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

// UpdateZettleSettings calls PATCH /v2/teams/{id}/integrations/zettle/connection-settings.
// Update Zettle connection settings.
func (r *IntegrationsResource) UpdateZettleSettings(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/zettle/connection-settings", map[string]string{"id": id})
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

// DisconnectZettle calls POST /v2/teams/{id}/integrations/zettle/disconnect.
// Disconnect Zettle.
func (r *IntegrationsResource) DisconnectZettle(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/zettle/disconnect", map[string]string{"id": id})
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

// GetZettleStatus calls GET /v2/teams/{id}/integrations/zettle/status.
// Get Zettle connection status.
func (r *IntegrationsResource) GetZettleStatus(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/zettle/status", map[string]string{"id": id})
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

// SyncZettle calls POST /v2/teams/{id}/integrations/zettle/sync.
// Run a Zettle sync.
func (r *IntegrationsResource) SyncZettle(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/teams/{id}/integrations/zettle/sync", map[string]string{"id": id})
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

// ListTeamIntegrations calls GET /v2/teams/integrations.
// Get stored integration status.
func (r *IntegrationsResource) ListTeamIntegrations(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/teams/integrations",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}
