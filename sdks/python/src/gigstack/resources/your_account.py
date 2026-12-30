from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class YourAccountResource(SyncResource):
    """Synchronous gigstack API v2 Your account resource (13 endpoints)."""

    def get_profile(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read your account profile (GET /v2/users/me)."""
        return self._transport.request(
            "GET",
            "/users/me",
            params=params,
            options=options,
        )

    def update_profile(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update your account profile (PATCH /v2/users/me)."""
        return self._transport.request(
            "PATCH",
            "/users/me",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def select_active_context(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Select your active team or billing account (POST /v2/users/me/active-context)."""
        return self._transport.request(
            "POST",
            "/users/me/active-context",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_mcp_tokens(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List your MCP token metadata (GET /v2/users/me/mcp-tokens)."""
        return self._transport.request(
            "GET",
            "/users/me/mcp-tokens",
            params=params,
            options=options,
        )

    def create_mcp_token(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired: Create a personal MCP token (POST /v2/users/me/mcp-tokens). Deprecated."""
        return self._transport.request(
            "POST",
            "/users/me/mcp-tokens",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    def revoke_mcp_token(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke a personal MCP token (DELETE /v2/users/me/mcp-tokens/{keyId})."""
        return self._transport.request(
            "DELETE",
            "/users/me/mcp-tokens/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            options=options,
        )

    def list_notifications(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List your notifications (GET /v2/users/me/notifications)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/users/me/notifications",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_notifications_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_notifications()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_notifications(page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def dismiss_notification(
        self,
        notification_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Dismiss a notification (DELETE /v2/users/me/notifications/{notificationId})."""
        return self._transport.request(
            "DELETE",
            "/users/me/notifications/{notificationId}",
            path_params={"notificationId": notification_id},
            params=params,
            options=options,
        )

    def mark_notification_read(
        self,
        notification_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Mark one notification as read (POST /v2/users/me/notifications/{notificationId}/read)."""
        return self._transport.request(
            "POST",
            "/users/me/notifications/{notificationId}/read",
            path_params={"notificationId": notification_id},
            params=params,
            body=body,
            options=options,
        )

    def mark_all_notifications_read(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Mark your notifications as read (POST /v2/users/me/notifications/read-all)."""
        return self._transport.request(
            "POST",
            "/users/me/notifications/read-all",
            params=params,
            body=body,
            options=options,
        )

    def count_unread_notifications(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Count your unread notifications (GET /v2/users/me/notifications/unread-count)."""
        return self._transport.request(
            "GET",
            "/users/me/notifications/unread-count",
            params=params,
            options=options,
        )

    def get_preferences(
        self,
        team_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read your team preferences (GET /v2/users/me/preferences/{teamId})."""
        return self._transport.request(
            "GET",
            "/users/me/preferences/{teamId}",
            path_params={"teamId": team_id},
            params=params,
            options=options,
        )

    def update_preferences(
        self,
        team_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update your team preferences (PATCH /v2/users/me/preferences/{teamId})."""
        return self._transport.request(
            "PATCH",
            "/users/me/preferences/{teamId}",
            path_params={"teamId": team_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncYourAccountResource(AsyncResource):
    """Asynchronous gigstack API v2 Your account resource (13 endpoints)."""

    async def get_profile(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read your account profile (GET /v2/users/me)."""
        return await self._transport.request(
            "GET",
            "/users/me",
            params=params,
            options=options,
        )

    async def update_profile(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update your account profile (PATCH /v2/users/me)."""
        return await self._transport.request(
            "PATCH",
            "/users/me",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def select_active_context(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Select your active team or billing account (POST /v2/users/me/active-context)."""
        return await self._transport.request(
            "POST",
            "/users/me/active-context",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_mcp_tokens(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List your MCP token metadata (GET /v2/users/me/mcp-tokens)."""
        return await self._transport.request(
            "GET",
            "/users/me/mcp-tokens",
            params=params,
            options=options,
        )

    async def create_mcp_token(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired: Create a personal MCP token (POST /v2/users/me/mcp-tokens). Deprecated."""
        return await self._transport.request(
            "POST",
            "/users/me/mcp-tokens",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    async def revoke_mcp_token(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke a personal MCP token (DELETE /v2/users/me/mcp-tokens/{keyId})."""
        return await self._transport.request(
            "DELETE",
            "/users/me/mcp-tokens/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            options=options,
        )

    async def list_notifications(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List your notifications (GET /v2/users/me/notifications)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/users/me/notifications",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_notifications_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_notifications()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_notifications(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def dismiss_notification(
        self,
        notification_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Dismiss a notification (DELETE /v2/users/me/notifications/{notificationId})."""
        return await self._transport.request(
            "DELETE",
            "/users/me/notifications/{notificationId}",
            path_params={"notificationId": notification_id},
            params=params,
            options=options,
        )

    async def mark_notification_read(
        self,
        notification_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Mark one notification as read (POST /v2/users/me/notifications/{notificationId}/read)."""
        return await self._transport.request(
            "POST",
            "/users/me/notifications/{notificationId}/read",
            path_params={"notificationId": notification_id},
            params=params,
            body=body,
            options=options,
        )

    async def mark_all_notifications_read(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Mark your notifications as read (POST /v2/users/me/notifications/read-all)."""
        return await self._transport.request(
            "POST",
            "/users/me/notifications/read-all",
            params=params,
            body=body,
            options=options,
        )

    async def count_unread_notifications(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Count your unread notifications (GET /v2/users/me/notifications/unread-count)."""
        return await self._transport.request(
            "GET",
            "/users/me/notifications/unread-count",
            params=params,
            options=options,
        )

    async def get_preferences(
        self,
        team_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read your team preferences (GET /v2/users/me/preferences/{teamId})."""
        return await self._transport.request(
            "GET",
            "/users/me/preferences/{teamId}",
            path_params={"teamId": team_id},
            params=params,
            options=options,
        )

    async def update_preferences(
        self,
        team_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update your team preferences (PATCH /v2/users/me/preferences/{teamId})."""
        return await self._transport.request(
            "PATCH",
            "/users/me/preferences/{teamId}",
            path_params={"teamId": team_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
