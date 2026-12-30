package gigstack

import (
	"context"
	"net/http"
)

// SatCatalogsResource provides access to gigstack API v2 sat catalogs endpoints.
type SatCatalogsResource struct {
	client *Client
}

// Health calls GET /v2/catalogs/health.
// Health check.
func (r *SatCatalogsResource) Health(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/catalogs/health",
		auth:       "none",
		unwrapMode: "raw",
	}, opts...)
}

// SearchProductKeys calls GET /v2/catalogs/product-keys.
// Search SAT product keys.
func (r *SatCatalogsResource) SearchProductKeys(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/catalogs/product-keys",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// SearchProductKeysAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/catalogs/product-keys (page pagination).
func (r *SatCatalogsResource) SearchProductKeysAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStylePage, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.SearchProductKeys(pageCtx, pageParams, opts...)
	})
}

// SearchUnitKeys calls GET /v2/catalogs/unit-keys.
// Search SAT unit keys.
func (r *SatCatalogsResource) SearchUnitKeys(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/catalogs/unit-keys",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// SearchUnitKeysAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/catalogs/unit-keys (page pagination).
func (r *SatCatalogsResource) SearchUnitKeysAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStylePage, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.SearchUnitKeys(pageCtx, pageParams, opts...)
	})
}
