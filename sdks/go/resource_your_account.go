package gigstack

import (
	"context"
	"net/http"
)

// YourAccountResource provides access to gigstack API v2 your account endpoints.
type YourAccountResource struct {
	client *Client
}

// GetProfile calls GET /v2/users/me.
// Read your account profile.
func (r *YourAccountResource) GetProfile(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users/me",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// UpdateProfile calls PATCH /v2/users/me.
// Update your account profile.
func (r *YourAccountResource) UpdateProfile(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPatch,
		path:        "/users/me",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// SelectActiveContext calls POST /v2/users/me/active-context.
// Select your active team or billing account.
func (r *YourAccountResource) SelectActiveContext(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:      http.MethodPost,
		path:        "/users/me/active-context",
		body:        body,
		contentType: "application/json",
		auth:        "bearer",
		unwrapMode:  "data",
	}, opts...)
}

// ListMcpTokens calls GET /v2/users/me/mcp-tokens.
// List your MCP token metadata.
func (r *YourAccountResource) ListMcpTokens(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users/me/mcp-tokens",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// CreateMcpToken calls POST /v2/users/me/mcp-tokens.
// Retired: Create a personal MCP token.
//
// Deprecated: This endpoint is marked deprecated in the gigstack API v2 specification.
func (r *YourAccountResource) CreateMcpToken(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/users/me/mcp-tokens",
		body:       body,
		auth:       "bearer",
		unwrapMode: "raw",
	}, opts...)
}

// RevokeMcpToken calls DELETE /v2/users/me/mcp-tokens/{keyId}.
// Revoke a personal MCP token.
func (r *YourAccountResource) RevokeMcpToken(ctx context.Context, keyID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/mcp-tokens/{keyId}", map[string]string{"keyId": keyID})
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

// ListNotifications calls GET /v2/users/me/notifications.
// List your notifications.
func (r *YourAccountResource) ListNotifications(ctx context.Context, params Params, opts ...RequestOption) (*Page[Object], error) {
	return r.client.doPage(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users/me/notifications",
		query:      params,
		auth:       "bearer",
		unwrapMode: "page",
	}, opts...)
}

// ListNotificationsAutoPaging returns a PageIterator that automatically traverses
// all pages of GET /v2/users/me/notifications (cursor pagination).
func (r *YourAccountResource) ListNotificationsAutoPaging(ctx context.Context, params Params, opts ...RequestOption) *PageIterator[Object] {
	return NewPageIterator[Object](ctx, PaginationStyleCursor, params, func(pageCtx context.Context, pageParams Params) (*Page[Object], error) {
		return r.ListNotifications(pageCtx, pageParams, opts...)
	})
}

// DismissNotification calls DELETE /v2/users/me/notifications/{notificationId}.
// Dismiss a notification.
func (r *YourAccountResource) DismissNotification(ctx context.Context, notificationID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/notifications/{notificationId}", map[string]string{"notificationId": notificationID})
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

// MarkNotificationRead calls POST /v2/users/me/notifications/{notificationId}/read.
// Mark one notification as read.
func (r *YourAccountResource) MarkNotificationRead(ctx context.Context, notificationID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/notifications/{notificationId}/read", map[string]string{"notificationId": notificationID})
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

// MarkAllNotificationsRead calls POST /v2/users/me/notifications/read-all.
// Mark your notifications as read.
func (r *YourAccountResource) MarkAllNotificationsRead(ctx context.Context, body any, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodPost,
		path:       "/users/me/notifications/read-all",
		body:       body,
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// CountUnreadNotifications calls GET /v2/users/me/notifications/unread-count.
// Count your unread notifications.
func (r *YourAccountResource) CountUnreadNotifications(ctx context.Context, opts ...RequestOption) (any, error) {
	return r.client.do(ctx, requestSpec{
		method:     http.MethodGet,
		path:       "/users/me/notifications/unread-count",
		auth:       "bearer",
		unwrapMode: "data",
	}, opts...)
}

// GetPreferences calls GET /v2/users/me/preferences/{teamId}.
// Read your team preferences.
func (r *YourAccountResource) GetPreferences(ctx context.Context, teamID string, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/preferences/{teamId}", map[string]string{"teamId": teamID})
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

// UpdatePreferences calls PATCH /v2/users/me/preferences/{teamId}.
// Update your team preferences.
func (r *YourAccountResource) UpdatePreferences(ctx context.Context, teamID string, body any, opts ...RequestOption) (any, error) {
	path, err := interpolatePath("/users/me/preferences/{teamId}", map[string]string{"teamId": teamID})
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
