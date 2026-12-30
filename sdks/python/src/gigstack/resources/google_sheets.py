from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class GoogleSheetsResource(SyncResource):
    """Synchronous gigstack API v2 Google Sheets resource (12 endpoints)."""

    def disconnect_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Google Sheets (deprecated DELETE) (DELETE /v2/sheets). Deprecated."""
        return self._transport.request(
            "DELETE",
            "/sheets",
            params=params,
            options=options,
        )

    def get_connection(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get Google Sheets connection status (GET /v2/sheets)."""
        return self._transport.request(
            "GET",
            "/sheets",
            params=params,
            options=options,
        )

    def connect(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Connect a Google spreadsheet (POST /v2/sheets/connect)."""
        return self._transport.request(
            "POST",
            "/sheets/connect",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def disconnect(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Google Sheets (POST /v2/sheets/disconnect)."""
        return self._transport.request(
            "POST",
            "/sheets/disconnect",
            params=params,
            body=body,
            options=options,
        )

    def enable(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Enable Google Sheets imports (POST /v2/sheets/enable)."""
        return self._transport.request(
            "POST",
            "/sheets/enable",
            params=params,
            body=body,
            options=options,
        )

    def get_fields(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List mappable Google Sheets fields (GET /v2/sheets/fields)."""
        return self._transport.request(
            "GET",
            "/sheets/fields",
            params=params,
            options=options,
        )

    def refresh_headers(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Refresh Google Sheets headers (GET /v2/sheets/headers)."""
        return self._transport.request(
            "GET",
            "/sheets/headers",
            params=params,
            options=options,
        )

    def update_mapping(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Save a Google Sheets import mapping (PUT /v2/sheets/mapping)."""
        return self._transport.request(
            "PUT",
            "/sheets/mapping",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def pause(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Pause Google Sheets imports (POST /v2/sheets/pause)."""
        return self._transport.request(
            "POST",
            "/sheets/pause",
            params=params,
            body=body,
            options=options,
        )

    def preview(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Preview a Google Sheets import (POST /v2/sheets/preview)."""
        return self._transport.request(
            "POST",
            "/sheets/preview",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_rows(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List the latest Google Sheets row outcomes (GET /v2/sheets/rows)."""
        return self._transport.request(
            "GET",
            "/sheets/rows",
            params=params,
            options=options,
        )

    def sync(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Queue a Google Sheets sync (POST /v2/sheets/sync)."""
        return self._transport.request(
            "POST",
            "/sheets/sync",
            params=params,
            body=body,
            options=options,
        )


class AsyncGoogleSheetsResource(AsyncResource):
    """Asynchronous gigstack API v2 Google Sheets resource (12 endpoints)."""

    async def disconnect_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Google Sheets (deprecated DELETE) (DELETE /v2/sheets). Deprecated."""
        return await self._transport.request(
            "DELETE",
            "/sheets",
            params=params,
            options=options,
        )

    async def get_connection(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get Google Sheets connection status (GET /v2/sheets)."""
        return await self._transport.request(
            "GET",
            "/sheets",
            params=params,
            options=options,
        )

    async def connect(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Connect a Google spreadsheet (POST /v2/sheets/connect)."""
        return await self._transport.request(
            "POST",
            "/sheets/connect",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def disconnect(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Disconnect Google Sheets (POST /v2/sheets/disconnect)."""
        return await self._transport.request(
            "POST",
            "/sheets/disconnect",
            params=params,
            body=body,
            options=options,
        )

    async def enable(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Enable Google Sheets imports (POST /v2/sheets/enable)."""
        return await self._transport.request(
            "POST",
            "/sheets/enable",
            params=params,
            body=body,
            options=options,
        )

    async def get_fields(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List mappable Google Sheets fields (GET /v2/sheets/fields)."""
        return await self._transport.request(
            "GET",
            "/sheets/fields",
            params=params,
            options=options,
        )

    async def refresh_headers(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Refresh Google Sheets headers (GET /v2/sheets/headers)."""
        return await self._transport.request(
            "GET",
            "/sheets/headers",
            params=params,
            options=options,
        )

    async def update_mapping(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Save a Google Sheets import mapping (PUT /v2/sheets/mapping)."""
        return await self._transport.request(
            "PUT",
            "/sheets/mapping",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def pause(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Pause Google Sheets imports (POST /v2/sheets/pause)."""
        return await self._transport.request(
            "POST",
            "/sheets/pause",
            params=params,
            body=body,
            options=options,
        )

    async def preview(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Preview a Google Sheets import (POST /v2/sheets/preview)."""
        return await self._transport.request(
            "POST",
            "/sheets/preview",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_rows(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List the latest Google Sheets row outcomes (GET /v2/sheets/rows)."""
        return await self._transport.request(
            "GET",
            "/sheets/rows",
            params=params,
            options=options,
        )

    async def sync(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Queue a Google Sheets sync (POST /v2/sheets/sync)."""
        return await self._transport.request(
            "POST",
            "/sheets/sync",
            params=params,
            body=body,
            options=options,
        )
