from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class APIKeysResource(SyncResource):
    """Synchronous gigstack API v2 API keys resource (12 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List API credential metadata (GET /v2/api-keys)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/api-keys",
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

        return auto_paging_iter(_fetch, params, "cursor")

    def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired: Create live and test API credentials (POST /v2/api-keys). Deprecated."""
        return self._transport.request(
            "POST",
            "/api-keys",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    def revoke(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an API credential (DELETE /v2/api-keys/{keyId})."""
        return self._transport.request(
            "DELETE",
            "/api-keys/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            options=options,
        )

    def emergency_revoke(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke legacy team API and MCP credentials (POST /v2/api-keys/emergency-revoke)."""
        return self._transport.request(
            "POST",
            "/api-keys/emergency-revoke",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def rotate(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired: Rotate live and test API credentials (POST /v2/api-keys/rotate). Deprecated."""
        return self._transport.request(
            "POST",
            "/api-keys/rotate",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    def list_scoped(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List named and legacy key metadata (GET /v2/users/me/scoped-api-keys)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/users/me/scoped-api-keys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_scoped_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_scoped()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_scoped(page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def revoke_scoped(
        self,
        key_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke only one authorized key with a persisted operation UUID (DELETE /v2/users/me/scoped-api-keys/{keyId})."""
        return self._transport.request(
            "DELETE",
            "/users/me/scoped-api-keys/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_scoped(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read exact safe key scope and permissions (GET /v2/users/me/scoped-api-keys/{keyId})."""
        return self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            options=options,
        )

    def list_scoped_audit(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Read safe per-key lifecycle audit (GET /v2/users/me/scoped-api-keys/{keyId}/audit)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/{keyId}/audit",
            path_params={"keyId": key_id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_scoped_audit_auto_paging(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_scoped_audit()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_scoped_audit(key_id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def retrieve_scoped_emergency_revocation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read saved owner scoped-key emergency status (GET /v2/users/me/scoped-api-keys/emergency-revocations/{operationId})."""
        return self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/emergency-revocations/{operationId}",
            path_params={"operationId": operation_id},
            params=params,
            options=options,
        )

    def emergency_revoke_scoped(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke all billing-account scoped keys with a saved operation UUID (POST /v2/users/me/scoped-api-keys/emergency-revoke)."""
        return self._transport.request(
            "POST",
            "/users/me/scoped-api-keys/emergency-revoke",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_scoped_policy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read eligible exact team/action/manager policy (GET /v2/users/me/scoped-api-keys/policy)."""
        return self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/policy",
            params=params,
            options=options,
        )


class AsyncAPIKeysResource(AsyncResource):
    """Asynchronous gigstack API v2 API keys resource (12 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List API credential metadata (GET /v2/api-keys)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/api-keys",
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

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired: Create live and test API credentials (POST /v2/api-keys). Deprecated."""
        return await self._transport.request(
            "POST",
            "/api-keys",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    async def revoke(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an API credential (DELETE /v2/api-keys/{keyId})."""
        return await self._transport.request(
            "DELETE",
            "/api-keys/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            options=options,
        )

    async def emergency_revoke(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke legacy team API and MCP credentials (POST /v2/api-keys/emergency-revoke)."""
        return await self._transport.request(
            "POST",
            "/api-keys/emergency-revoke",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def rotate(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Retired: Rotate live and test API credentials (POST /v2/api-keys/rotate). Deprecated."""
        return await self._transport.request(
            "POST",
            "/api-keys/rotate",
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    async def list_scoped(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List named and legacy key metadata (GET /v2/users/me/scoped-api-keys)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/users/me/scoped-api-keys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_scoped_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_scoped()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_scoped(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def revoke_scoped(
        self,
        key_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke only one authorized key with a persisted operation UUID (DELETE /v2/users/me/scoped-api-keys/{keyId})."""
        return await self._transport.request(
            "DELETE",
            "/users/me/scoped-api-keys/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_scoped(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read exact safe key scope and permissions (GET /v2/users/me/scoped-api-keys/{keyId})."""
        return await self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/{keyId}",
            path_params={"keyId": key_id},
            params=params,
            options=options,
        )

    async def list_scoped_audit(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Read safe per-key lifecycle audit (GET /v2/users/me/scoped-api-keys/{keyId}/audit)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/{keyId}/audit",
            path_params={"keyId": key_id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_scoped_audit_auto_paging(
        self,
        key_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_scoped_audit()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_scoped_audit(key_id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def retrieve_scoped_emergency_revocation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read saved owner scoped-key emergency status (GET /v2/users/me/scoped-api-keys/emergency-revocations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/emergency-revocations/{operationId}",
            path_params={"operationId": operation_id},
            params=params,
            options=options,
        )

    async def emergency_revoke_scoped(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke all billing-account scoped keys with a saved operation UUID (POST /v2/users/me/scoped-api-keys/emergency-revoke)."""
        return await self._transport.request(
            "POST",
            "/users/me/scoped-api-keys/emergency-revoke",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_scoped_policy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read eligible exact team/action/manager policy (GET /v2/users/me/scoped-api-keys/policy)."""
        return await self._transport.request(
            "GET",
            "/users/me/scoped-api-keys/policy",
            params=params,
            options=options,
        )
