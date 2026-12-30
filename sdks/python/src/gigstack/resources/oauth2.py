from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class OAuth2Resource(SyncResource):
    """Synchronous gigstack API v2 OAuth 2.0 resource (7 endpoints)."""

    def authorize(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Initiate OAuth 2.0 PKCE authorization consent flow (GET /v2/oauth2/authorize)."""
        return self._transport.request(
            "GET",
            "/oauth2/authorize",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    def refresh_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Rotate refresh token via query params (legacy; prefer POST) (GET /v2/oauth2/refresh). Deprecated."""
        return self._transport.request(
            "GET",
            "/oauth2/refresh",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    def refresh(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Rotate refresh token and obtain fresh live/test access tokens (POST /v2/oauth2/refresh)."""
        return self._transport.request(
            "POST",
            "/oauth2/refresh",
            params=params,
            body=body,
            content_type="application/x-www-form-urlencoded",
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    def revoke_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an OAuth token via query params (legacy; prefer POST) (GET /v2/oauth2/revoke). Deprecated."""
        return self._transport.request(
            "GET",
            "/oauth2/revoke",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    def revoke(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an OAuth access or refresh token (and its paired token) (POST /v2/oauth2/revoke)."""
        return self._transport.request(
            "POST",
            "/oauth2/revoke",
            params=params,
            body=body,
            content_type="application/x-www-form-urlencoded",
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    def token_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Exchange authorization code via query params (legacy; prefer POST) (GET /v2/oauth2/token). Deprecated."""
        return self._transport.request(
            "GET",
            "/oauth2/token",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    def token(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Exchange authorization code + PKCE verifier for live/test access tokens and refresh token (POST /v2/oauth2/token)."""
        return self._transport.request(
            "POST",
            "/oauth2/token",
            params=params,
            body=body,
            content_type="application/x-www-form-urlencoded",
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )


class AsyncOAuth2Resource(AsyncResource):
    """Asynchronous gigstack API v2 OAuth 2.0 resource (7 endpoints)."""

    async def authorize(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Initiate OAuth 2.0 PKCE authorization consent flow (GET /v2/oauth2/authorize)."""
        return await self._transport.request(
            "GET",
            "/oauth2/authorize",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    async def refresh_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Rotate refresh token via query params (legacy; prefer POST) (GET /v2/oauth2/refresh). Deprecated."""
        return await self._transport.request(
            "GET",
            "/oauth2/refresh",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    async def refresh(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Rotate refresh token and obtain fresh live/test access tokens (POST /v2/oauth2/refresh)."""
        return await self._transport.request(
            "POST",
            "/oauth2/refresh",
            params=params,
            body=body,
            content_type="application/x-www-form-urlencoded",
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    async def revoke_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an OAuth token via query params (legacy; prefer POST) (GET /v2/oauth2/revoke). Deprecated."""
        return await self._transport.request(
            "GET",
            "/oauth2/revoke",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    async def revoke(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke an OAuth access or refresh token (and its paired token) (POST /v2/oauth2/revoke)."""
        return await self._transport.request(
            "POST",
            "/oauth2/revoke",
            params=params,
            body=body,
            content_type="application/x-www-form-urlencoded",
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    async def token_legacy(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Exchange authorization code via query params (legacy; prefer POST) (GET /v2/oauth2/token). Deprecated."""
        return await self._transport.request(
            "GET",
            "/oauth2/token",
            params=params,
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )

    async def token(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Exchange authorization code + PKCE verifier for live/test access tokens and refresh token (POST /v2/oauth2/token)."""
        return await self._transport.request(
            "POST",
            "/oauth2/token",
            params=params,
            body=body,
            content_type="application/x-www-form-urlencoded",
            auth="oauth2_public",
            unwrap_mode="raw",
            options=options,
        )
