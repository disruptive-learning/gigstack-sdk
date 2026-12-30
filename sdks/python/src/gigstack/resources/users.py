from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class UsersResource(SyncResource):
    """Synchronous gigstack API v2 Users resource (14 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List users (GET /v2/users)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/users",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create user (POST /v2/users)."""
        return self._transport.request(
            "POST",
            "/users",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove a user from administered teams (DELETE /v2/users/{id})."""
        return self._transport.request(
            "DELETE",
            "/users/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get user (GET /v2/users/{id})."""
        return self._transport.request(
            "GET",
            "/users/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def update(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update user (PUT /v2/users/{id})."""
        return self._transport.request(
            "PUT",
            "/users/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def prepare_password_reset(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare one reset email (POST /v2/users/{id}/password-reset-operations)."""
        return self._transport.request(
            "POST",
            "/users/{id}/password-reset-operations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def cancel_password_reset(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel an untouched reset preparation (DELETE /v2/users/{id}/password-reset-operations/{operationId})."""
        return self._transport.request(
            "DELETE",
            "/users/{id}/password-reset-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def retrieve_password_reset(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read saved reset email status (GET /v2/users/{id}/password-reset-operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/users/{id}/password-reset-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def execute_password_reset(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Request the prepared reset email (POST /v2/users/{id}/password-reset-operations/{operationId}/execute)."""
        return self._transport.request(
            "POST",
            "/users/{id}/password-reset-operations/{operationId}/execute",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def prepare_password_reset_recovery(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare privately reviewed reset recovery (POST /v2/users/{id}/password-reset-recoveries)."""
        return self._transport.request(
            "POST",
            "/users/{id}/password-reset-recoveries",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_password_reset_recovery(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read safe reset recovery status (GET /v2/users/{id}/password-reset-recoveries/{operationId})."""
        return self._transport.request(
            "GET",
            "/users/{id}/password-reset-recoveries/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/users/health)."""
        return self._transport.request(
            "GET",
            "/users/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    def create_login_link(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Legacy direct login link (deprecated) (POST /v2/users/login-link). Deprecated."""
        return self._transport.request(
            "POST",
            "/users/login-link",
            params=params,
            body=body,
            options=options,
        )

    def reset_password_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired direct password-reset email (POST /v2/users/reset-password/{id}). Deprecated."""
        return self._transport.request(
            "POST",
            "/users/reset-password/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )


class AsyncUsersResource(AsyncResource):
    """Asynchronous gigstack API v2 Users resource (14 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List users (GET /v2/users)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/users",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create user (POST /v2/users)."""
        return await self._transport.request(
            "POST",
            "/users",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove a user from administered teams (DELETE /v2/users/{id})."""
        return await self._transport.request(
            "DELETE",
            "/users/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get user (GET /v2/users/{id})."""
        return await self._transport.request(
            "GET",
            "/users/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def update(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update user (PUT /v2/users/{id})."""
        return await self._transport.request(
            "PUT",
            "/users/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def prepare_password_reset(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare one reset email (POST /v2/users/{id}/password-reset-operations)."""
        return await self._transport.request(
            "POST",
            "/users/{id}/password-reset-operations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def cancel_password_reset(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel an untouched reset preparation (DELETE /v2/users/{id}/password-reset-operations/{operationId})."""
        return await self._transport.request(
            "DELETE",
            "/users/{id}/password-reset-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def retrieve_password_reset(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read saved reset email status (GET /v2/users/{id}/password-reset-operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/users/{id}/password-reset-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def execute_password_reset(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Request the prepared reset email (POST /v2/users/{id}/password-reset-operations/{operationId}/execute)."""
        return await self._transport.request(
            "POST",
            "/users/{id}/password-reset-operations/{operationId}/execute",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def prepare_password_reset_recovery(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare privately reviewed reset recovery (POST /v2/users/{id}/password-reset-recoveries)."""
        return await self._transport.request(
            "POST",
            "/users/{id}/password-reset-recoveries",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_password_reset_recovery(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read safe reset recovery status (GET /v2/users/{id}/password-reset-recoveries/{operationId})."""
        return await self._transport.request(
            "GET",
            "/users/{id}/password-reset-recoveries/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/users/health)."""
        return await self._transport.request(
            "GET",
            "/users/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    async def create_login_link(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Legacy direct login link (deprecated) (POST /v2/users/login-link). Deprecated."""
        return await self._transport.request(
            "POST",
            "/users/login-link",
            params=params,
            body=body,
            options=options,
        )

    async def reset_password_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired direct password-reset email (POST /v2/users/reset-password/{id}). Deprecated."""
        return await self._transport.request(
            "POST",
            "/users/reset-password/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )
