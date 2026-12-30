from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class AccountApprovalsResource(SyncResource):
    """Synchronous gigstack API v2 Account approvals resource (7 endpoints)."""

    def prepare(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare an account approval (POST /v2/users/me/account-approvals)."""
        return self._transport.request(
            "POST",
            "/users/me/account-approvals",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def cancel(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel a pending account approval (DELETE /v2/users/me/account-approvals/{id})."""
        return self._transport.request(
            "DELETE",
            "/users/me/account-approvals/{id}",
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
        """Read an account approval (GET /v2/users/me/account-approvals/{id})."""
        return self._transport.request(
            "GET",
            "/users/me/account-approvals/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def reconcile(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile managed identity provisioning evidence (POST /v2/users/me/account-approvals/{id}/reconcile)."""
        return self._transport.request(
            "POST",
            "/users/me/account-approvals/{id}/reconcile",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def revoke_invitation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an account invitation (DELETE /v2/users/me/account-invitations/{id})."""
        return self._transport.request(
            "DELETE",
            "/users/me/account-invitations/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_invitation(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read an account invitation (GET /v2/users/me/account-invitations/{id})."""
        return self._transport.request(
            "GET",
            "/users/me/account-invitations/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def resend_invitation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resend an account invitation (POST /v2/users/me/account-invitations/{id}/resend)."""
        return self._transport.request(
            "POST",
            "/users/me/account-invitations/{id}/resend",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncAccountApprovalsResource(AsyncResource):
    """Asynchronous gigstack API v2 Account approvals resource (7 endpoints)."""

    async def prepare(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare an account approval (POST /v2/users/me/account-approvals)."""
        return await self._transport.request(
            "POST",
            "/users/me/account-approvals",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def cancel(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel a pending account approval (DELETE /v2/users/me/account-approvals/{id})."""
        return await self._transport.request(
            "DELETE",
            "/users/me/account-approvals/{id}",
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
        """Read an account approval (GET /v2/users/me/account-approvals/{id})."""
        return await self._transport.request(
            "GET",
            "/users/me/account-approvals/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def reconcile(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile managed identity provisioning evidence (POST /v2/users/me/account-approvals/{id}/reconcile)."""
        return await self._transport.request(
            "POST",
            "/users/me/account-approvals/{id}/reconcile",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def revoke_invitation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an account invitation (DELETE /v2/users/me/account-invitations/{id})."""
        return await self._transport.request(
            "DELETE",
            "/users/me/account-invitations/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_invitation(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read an account invitation (GET /v2/users/me/account-invitations/{id})."""
        return await self._transport.request(
            "GET",
            "/users/me/account-invitations/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def resend_invitation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resend an account invitation (POST /v2/users/me/account-invitations/{id}/resend)."""
        return await self._transport.request(
            "POST",
            "/users/me/account-invitations/{id}/resend",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
