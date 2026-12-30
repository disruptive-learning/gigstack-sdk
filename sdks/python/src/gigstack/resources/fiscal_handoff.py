from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class FiscalHandoffResource(SyncResource):
    """Synchronous gigstack API v2 Fiscal handoff resource (5 endpoints)."""

    def get_fiscal_status(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read safe team fiscal status (GET /v2/teams/{id}/fiscal-status)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/fiscal-status",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def create_upload_session(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a secure fiscal upload session (POST /v2/teams/{id}/fiscal-upload-sessions)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/fiscal-upload-sessions",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def cancel_upload_session(
        self,
        id: str,
        session_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel a pending fiscal upload session (DELETE /v2/teams/{id}/fiscal-upload-sessions/{sessionId})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/fiscal-upload-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            options=options,
        )

    def retrieve_upload_session(
        self,
        id: str,
        session_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read a fiscal upload session (GET /v2/teams/{id}/fiscal-upload-sessions/{sessionId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/fiscal-upload-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            options=options,
        )

    def reconcile_upload_session(
        self,
        id: str,
        session_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile a fiscal upload outcome (POST /v2/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncFiscalHandoffResource(AsyncResource):
    """Asynchronous gigstack API v2 Fiscal handoff resource (5 endpoints)."""

    async def get_fiscal_status(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read safe team fiscal status (GET /v2/teams/{id}/fiscal-status)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/fiscal-status",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def create_upload_session(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a secure fiscal upload session (POST /v2/teams/{id}/fiscal-upload-sessions)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/fiscal-upload-sessions",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def cancel_upload_session(
        self,
        id: str,
        session_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel a pending fiscal upload session (DELETE /v2/teams/{id}/fiscal-upload-sessions/{sessionId})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/fiscal-upload-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            options=options,
        )

    async def retrieve_upload_session(
        self,
        id: str,
        session_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read a fiscal upload session (GET /v2/teams/{id}/fiscal-upload-sessions/{sessionId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/fiscal-upload-sessions/{sessionId}",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            options=options,
        )

    async def reconcile_upload_session(
        self,
        id: str,
        session_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reconcile a fiscal upload outcome (POST /v2/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile",
            path_params={"id": id, "sessionId": session_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
