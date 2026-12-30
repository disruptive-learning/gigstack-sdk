from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class AuthResource(SyncResource):
    """Synchronous gigstack API v2 Auth resource (4 endpoints)."""

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/auth/health)."""
        return self._transport.request(
            "GET",
            "/auth/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    def create_sandbox(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Exchange an approved browser request for a test-only account (POST /v2/auth/sandbox)."""
        return self._transport.request(
            "POST",
            "/auth/sandbox",
            params=params,
            body=body,
            content_type="application/json",
            auth="none",
            options=options,
        )

    def claim_sandbox(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Claim a sandbox with the emailed code (POST /v2/auth/sandbox/claim)."""
        return self._transport.request(
            "POST",
            "/auth/sandbox/claim",
            params=params,
            body=body,
            content_type="application/json",
            auth="none",
            options=options,
        )

    def verify_sandbox(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Browser verification for new agent accounts (POST /v2/auth/sandbox/verify)."""
        return self._transport.request(
            "POST",
            "/auth/sandbox/verify",
            params=params,
            body=body,
            content_type="application/json",
            auth="none",
            options=options,
        )


class AsyncAuthResource(AsyncResource):
    """Asynchronous gigstack API v2 Auth resource (4 endpoints)."""

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/auth/health)."""
        return await self._transport.request(
            "GET",
            "/auth/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    async def create_sandbox(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Exchange an approved browser request for a test-only account (POST /v2/auth/sandbox)."""
        return await self._transport.request(
            "POST",
            "/auth/sandbox",
            params=params,
            body=body,
            content_type="application/json",
            auth="none",
            options=options,
        )

    async def claim_sandbox(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Claim a sandbox with the emailed code (POST /v2/auth/sandbox/claim)."""
        return await self._transport.request(
            "POST",
            "/auth/sandbox/claim",
            params=params,
            body=body,
            content_type="application/json",
            auth="none",
            options=options,
        )

    async def verify_sandbox(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Browser verification for new agent accounts (POST /v2/auth/sandbox/verify)."""
        return await self._transport.request(
            "POST",
            "/auth/sandbox/verify",
            params=params,
            body=body,
            content_type="application/json",
            auth="none",
            options=options,
        )
