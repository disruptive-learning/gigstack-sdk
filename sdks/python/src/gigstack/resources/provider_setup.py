from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class ProviderSetupResource(SyncResource):
    """Synchronous gigstack API v2 Provider setup resource (4 endpoints)."""

    def create_session(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create provider browser setup session (POST /v2/teams/{id}/integration-connection-sessions)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integration-connection-sessions",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def cancel_session(
        self,
        id: str,
        session_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel pending provider setup (DELETE /v2/teams/{id}/integration-connection-sessions/{sessionId})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/integration-connection-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve_session(
        self,
        id: str,
        session_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read provider setup outcome (GET /v2/teams/{id}/integration-connection-sessions/{sessionId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/integration-connection-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            options=options,
        )

    def reconcile_session(
        self,
        id: str,
        session_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile an existing provider attempt (POST /v2/teams/{id}/integration-connection-sessions/{sessionId}/reconcile)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/integration-connection-sessions/{sessionId}/reconcile",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncProviderSetupResource(AsyncResource):
    """Asynchronous gigstack API v2 Provider setup resource (4 endpoints)."""

    async def create_session(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create provider browser setup session (POST /v2/teams/{id}/integration-connection-sessions)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integration-connection-sessions",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def cancel_session(
        self,
        id: str,
        session_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel pending provider setup (DELETE /v2/teams/{id}/integration-connection-sessions/{sessionId})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/integration-connection-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve_session(
        self,
        id: str,
        session_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read provider setup outcome (GET /v2/teams/{id}/integration-connection-sessions/{sessionId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/integration-connection-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            options=options,
        )

    async def reconcile_session(
        self,
        id: str,
        session_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile an existing provider attempt (POST /v2/teams/{id}/integration-connection-sessions/{sessionId}/reconcile)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/integration-connection-sessions/{sessionId}/reconcile",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
