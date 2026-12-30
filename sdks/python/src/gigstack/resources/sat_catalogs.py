from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class SatCatalogsResource(SyncResource):
    """Synchronous gigstack API v2 SAT catalogs resource (3 endpoints)."""

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/catalogs/health)."""
        return self._transport.request(
            "GET",
            "/catalogs/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    def search_product_keys(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search SAT product keys (GET /v2/catalogs/product-keys)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/catalogs/product-keys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def search_product_keys_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from search_product_keys()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.search_product_keys(page_params, options=options)

        return auto_paging_iter(_fetch, params, "page")

    def search_unit_keys(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search SAT unit keys (GET /v2/catalogs/unit-keys)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/catalogs/unit-keys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def search_unit_keys_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from search_unit_keys()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.search_unit_keys(page_params, options=options)

        return auto_paging_iter(_fetch, params, "page")


class AsyncSatCatalogsResource(AsyncResource):
    """Asynchronous gigstack API v2 SAT catalogs resource (3 endpoints)."""

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/catalogs/health)."""
        return await self._transport.request(
            "GET",
            "/catalogs/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    async def search_product_keys(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search SAT product keys (GET /v2/catalogs/product-keys)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/catalogs/product-keys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def search_product_keys_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from search_product_keys()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.search_product_keys(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "page")

    async def search_unit_keys(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """Search SAT unit keys (GET /v2/catalogs/unit-keys)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/catalogs/unit-keys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def search_unit_keys_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from search_unit_keys()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.search_unit_keys(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "page")
