from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class PricingResource(SyncResource):
    """Synchronous gigstack API v2 Pricing resource (1 endpoints)."""

    def get(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read the public price list (GET /v2/pricing)."""
        return self._transport.request(
            "GET",
            "/pricing",
            params=params,
            auth="none",
            options=options,
        )


class AsyncPricingResource(AsyncResource):
    """Asynchronous gigstack API v2 Pricing resource (1 endpoints)."""

    async def get(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read the public price list (GET /v2/pricing)."""
        return await self._transport.request(
            "GET",
            "/pricing",
            params=params,
            auth="none",
            options=options,
        )
