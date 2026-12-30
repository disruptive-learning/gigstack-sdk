from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class EmailDomainResource(SyncResource):
    """Synchronous gigstack API v2 Email domain resource (7 endpoints)."""

    def remove(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove current custom email domain (DELETE /v2/teams/{id}/email-domain)."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/email-domain",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read custom email domain and DNS state (GET /v2/teams/{id}/email-domain)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/email-domain",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def set(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Set custom email domain (PUT /v2/teams/{id}/email-domain)."""
        return self._transport.request(
            "PUT",
            "/teams/{id}/email-domain",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read email-domain operation (GET /v2/teams/{id}/email-domain/operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/email-domain/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def reconcile_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile email-domain operation without replay (POST /v2/teams/{id}/email-domain/operations/{operationId}/reconcile)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/email-domain/operations/{operationId}/reconcile",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def resolve_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Release unresolved email-domain operation (POST /v2/teams/{id}/email-domain/operations/{operationId}/resolve)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/email-domain/operations/{operationId}/resolve",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def validate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Validate custom email DNS (POST /v2/teams/{id}/email-domain/validate)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/email-domain/validate",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncEmailDomainResource(AsyncResource):
    """Asynchronous gigstack API v2 Email domain resource (7 endpoints)."""

    async def remove(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove current custom email domain (DELETE /v2/teams/{id}/email-domain)."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/email-domain",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read custom email domain and DNS state (GET /v2/teams/{id}/email-domain)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/email-domain",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def set(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Set custom email domain (PUT /v2/teams/{id}/email-domain)."""
        return await self._transport.request(
            "PUT",
            "/teams/{id}/email-domain",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read email-domain operation (GET /v2/teams/{id}/email-domain/operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/email-domain/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def reconcile_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile email-domain operation without replay (POST /v2/teams/{id}/email-domain/operations/{operationId}/reconcile)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/email-domain/operations/{operationId}/reconcile",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def resolve_operation(
        self,
        id: str,
        operation_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Release unresolved email-domain operation (POST /v2/teams/{id}/email-domain/operations/{operationId}/resolve)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/email-domain/operations/{operationId}/resolve",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def validate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Validate custom email DNS (POST /v2/teams/{id}/email-domain/validate)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/email-domain/validate",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
