from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class SatListsResource(SyncResource):
    """Synchronous gigstack API v2 SAT lists resource (3 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List SAT lists and sync status (GET /v2/sat-lists)."""
        return self._transport.request(
            "GET",
            "/sat-lists",
            params=params,
            options=options,
        )

    def get_opinion32d(
        self,
        rfc: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Consult the SAT "Opinión del Cumplimiento" (32-D) for an RFC (GET /v2/sat-lists/32d/{rfc})."""
        return self._transport.request(
            "GET",
            "/sat-lists/32d/{rfc}",
            path_params={"rfc": rfc},
            params=params,
            options=options,
        )

    def check_rfc(
        self,
        rfc: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Check an RFC against the SAT lists (GET /v2/sat-lists/check/{rfc})."""
        return self._transport.request(
            "GET",
            "/sat-lists/check/{rfc}",
            path_params={"rfc": rfc},
            params=params,
            options=options,
        )


class AsyncSatListsResource(AsyncResource):
    """Asynchronous gigstack API v2 SAT lists resource (3 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List SAT lists and sync status (GET /v2/sat-lists)."""
        return await self._transport.request(
            "GET",
            "/sat-lists",
            params=params,
            options=options,
        )

    async def get_opinion32d(
        self,
        rfc: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Consult the SAT "Opinión del Cumplimiento" (32-D) for an RFC (GET /v2/sat-lists/32d/{rfc})."""
        return await self._transport.request(
            "GET",
            "/sat-lists/32d/{rfc}",
            path_params={"rfc": rfc},
            params=params,
            options=options,
        )

    async def check_rfc(
        self,
        rfc: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Check an RFC against the SAT lists (GET /v2/sat-lists/check/{rfc})."""
        return await self._transport.request(
            "GET",
            "/sat-lists/check/{rfc}",
            path_params={"rfc": rfc},
            params=params,
            options=options,
        )
