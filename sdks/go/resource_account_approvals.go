package gigstack

import (
	"context"
	"net/http"
)

// AccountApprovalsResource provides access to gigstack API v2 account approvals endpoints.
type AccountApprovalsResource struct {
	client *Client
}

// Prepare calls POST /v2/users/me/account-approvals.
// Prepare an account approval.
func (r *AccountApprovalsResource) Prepare(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/users/me/account-approvals",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// Cancel calls DELETE /v2/users/me/account-approvals/{id}.
// Cancel a pending account approval.
func (r *AccountApprovalsResource) Cancel(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/account-approvals/{id}", map[string]string{"id": id})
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

// Retrieve calls GET /v2/users/me/account-approvals/{id}.
// Read an account approval.
func (r *AccountApprovalsResource) Retrieve(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/account-approvals/{id}", map[string]string{"id": id})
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

// Reconcile calls POST /v2/users/me/account-approvals/{id}/reconcile.
// Reconcile managed identity provisioning evidence.
func (r *AccountApprovalsResource) Reconcile(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/account-approvals/{id}/reconcile", map[string]string{"id": id})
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

// RevokeInvitation calls DELETE /v2/users/me/account-invitations/{id}.
// Revoke an account invitation.
func (r *AccountApprovalsResource) RevokeInvitation(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/account-invitations/{id}", map[string]string{"id": id})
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

// RetrieveInvitation calls GET /v2/users/me/account-invitations/{id}.
// Read an account invitation.
func (r *AccountApprovalsResource) RetrieveInvitation(ctx context.Context, id string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/account-invitations/{id}", map[string]string{"id": id})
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

// ResendInvitation calls POST /v2/users/me/account-invitations/{id}/resend.
// Resend an account invitation.
func (r *AccountApprovalsResource) ResendInvitation(ctx context.Context, id string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/account-invitations/{id}/resend", map[string]string{"id": id})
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
