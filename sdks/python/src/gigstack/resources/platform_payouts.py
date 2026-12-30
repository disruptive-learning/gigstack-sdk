from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import FileInput, coerce_file_upload
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class PlatformPayoutsResource(SyncResource):
    """Synchronous gigstack API v2 Platform payouts resource (5 endpoints)."""

    def create_run(
        self,
        *,
        movements_file: FileInput,
        commissions_file: FileInput,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload files and plan a platform payouts run (POST /v2/platform-payouts)."""
        return self._transport.request(
            "POST",
            "/platform-payouts",
            params=params,
            files={"movements_file": coerce_file_upload(movements_file, default_filename="movements.csv"), "commissions_file": coerce_file_upload(commissions_file, default_filename="commissions.csv")},
            content_type="multipart/form-data",
            options=options,
        )

    def retrieve_run(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a platform payouts run (GET /v2/platform-payouts/{id})."""
        return self._transport.request(
            "GET",
            "/platform-payouts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def confirm_run(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Confirm a platform payouts run for stamping (POST /v2/platform-payouts/{id}/confirm)."""
        return self._transport.request(
            "POST",
            "/platform-payouts/{id}/confirm",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def list_movements(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List a platform payouts run's movements (GET /v2/platform-payouts/{id}/movements)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/platform-payouts/{id}/movements",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_movements_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_movements()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_movements(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/platform-payouts/health)."""
        return self._transport.request(
            "GET",
            "/platform-payouts/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )


class AsyncPlatformPayoutsResource(AsyncResource):
    """Asynchronous gigstack API v2 Platform payouts resource (5 endpoints)."""

    async def create_run(
        self,
        *,
        movements_file: FileInput,
        commissions_file: FileInput,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload files and plan a platform payouts run (POST /v2/platform-payouts)."""
        return await self._transport.request(
            "POST",
            "/platform-payouts",
            params=params,
            files={"movements_file": coerce_file_upload(movements_file, default_filename="movements.csv"), "commissions_file": coerce_file_upload(commissions_file, default_filename="commissions.csv")},
            content_type="multipart/form-data",
            options=options,
        )

    async def retrieve_run(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a platform payouts run (GET /v2/platform-payouts/{id})."""
        return await self._transport.request(
            "GET",
            "/platform-payouts/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def confirm_run(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Confirm a platform payouts run for stamping (POST /v2/platform-payouts/{id}/confirm)."""
        return await self._transport.request(
            "POST",
            "/platform-payouts/{id}/confirm",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def list_movements(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List a platform payouts run's movements (GET /v2/platform-payouts/{id}/movements)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/platform-payouts/{id}/movements",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_movements_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_movements()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_movements(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/platform-payouts/health)."""
        return await self._transport.request(
            "GET",
            "/platform-payouts/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )
