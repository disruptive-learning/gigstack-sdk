from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .._files import FileInput, coerce_file_upload
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class BrandingResource(SyncResource):
    """Synchronous gigstack API v2 Branding resource (7 endpoints)."""

    def get(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read team branding (GET /v2/teams/{id}/brand)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/brand",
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
        """Update supplied team branding fields (PATCH /v2/teams/{id}/brand)."""
        return self._transport.request(
            "PATCH",
            "/teams/{id}/brand",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def analyze_voice(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Analyze website brand voice without saving (POST /v2/teams/{id}/brand/analyze-voice)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/brand/analyze-voice",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete_logo(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove team logo (DELETE /v2/teams/{id}/brand/logo)."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/brand/logo",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def upload_logo(
        self,
        id: str,
        *,
        file: FileInput,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload team logo (POST /v2/teams/{id}/brand/logo)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/brand/logo",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="logo.png")},
            content_type="multipart/form-data",
            options=options,
        )

    def get_customer_portal(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read customer portal registration (GET /v2/teams/{id}/customer-portal)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/customer-portal",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def set_customer_portal(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register or rename customer portal (PUT /v2/teams/{id}/customer-portal)."""
        return self._transport.request(
            "PUT",
            "/teams/{id}/customer-portal",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncBrandingResource(AsyncResource):
    """Asynchronous gigstack API v2 Branding resource (7 endpoints)."""

    async def get(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read team branding (GET /v2/teams/{id}/brand)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/brand",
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
        """Update supplied team branding fields (PATCH /v2/teams/{id}/brand)."""
        return await self._transport.request(
            "PATCH",
            "/teams/{id}/brand",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def analyze_voice(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Analyze website brand voice without saving (POST /v2/teams/{id}/brand/analyze-voice)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/brand/analyze-voice",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete_logo(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove team logo (DELETE /v2/teams/{id}/brand/logo)."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/brand/logo",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def upload_logo(
        self,
        id: str,
        *,
        file: FileInput,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload team logo (POST /v2/teams/{id}/brand/logo)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/brand/logo",
            path_params={"id": id},
            params=params,
            files={"file": coerce_file_upload(file, default_filename="logo.png")},
            content_type="multipart/form-data",
            options=options,
        )

    async def get_customer_portal(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read customer portal registration (GET /v2/teams/{id}/customer-portal)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/customer-portal",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def set_customer_portal(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Register or rename customer portal (PUT /v2/teams/{id}/customer-portal)."""
        return await self._transport.request(
            "PUT",
            "/teams/{id}/customer-portal",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
