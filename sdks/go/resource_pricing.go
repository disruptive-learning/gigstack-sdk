package gigstack

import (
	"context"
	"net/http"
)

// PricingResource provides access to gigstack API v2 pricing endpoints.
type PricingResource struct {
	client *Client
}

// Get calls GET /v2/pricing.
// Read the public price list.
func (r *PricingResource) Get(ctx context.Context, params Params, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/pricing",
		query:      params,
		auth:       "none",
		unwrapMode: "data",
	}, opts...)
}
