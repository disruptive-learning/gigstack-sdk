package gigstack

import (
	"context"
	"net/http"
)

// SatListsResource provides access to gigstack API v2 sat lists endpoints.
type SatListsResource struct {
	client *Client
}

// List calls GET /v2/sat-lists.
// List SAT lists and sync status.
func (r *SatListsResource) List(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/sat-lists",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetOpinion32d calls GET /v2/sat-lists/32d/{rfc}.
// Consult the SAT "Opinión del Cumplimiento" (32-D) for an RFC.
func (r *SatListsResource) GetOpinion32d(ctx context.Context, rfc string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/sat-lists/32d/{rfc}", map[string]string{"rfc": rfc})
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

// CheckRfc calls GET /v2/sat-lists/check/{rfc}.
// Check an RFC against the SAT lists.
func (r *SatListsResource) CheckRfc(ctx context.Context, rfc string, params Params, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/sat-lists/check/{rfc}", map[string]string{"rfc": rfc})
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
