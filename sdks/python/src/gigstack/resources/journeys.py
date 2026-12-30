from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class JourneysResource(SyncResource):
    """Synchronous gigstack API v2 Journeys resource (11 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List journeys (GET /v2/journeys)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/journeys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a draft journey (POST /v2/journeys)."""
        return self._transport.request(
            "POST",
            "/journeys",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete a draft or archived journey (DELETE /v2/journeys/{id})."""
        return self._transport.request(
            "DELETE",
            "/journeys/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a journey (GET /v2/journeys/{id})."""
        return self._transport.request(
            "GET",
            "/journeys/{id}",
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
        """Update a journey draft (PUT /v2/journeys/{id})."""
        return self._transport.request(
            "PUT",
            "/journeys/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def clone(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Clone a journey (POST /v2/journeys/{id}/clone)."""
        return self._transport.request(
            "POST",
            "/journeys/{id}/clone",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def pause(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Pause a journey (POST /v2/journeys/{id}/pause)."""
        return self._transport.request(
            "POST",
            "/journeys/{id}/pause",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def publish(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Publish a journey (POST /v2/journeys/{id}/publish)."""
        return self._transport.request(
            "POST",
            "/journeys/{id}/publish",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def list_runs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List the latest journey runs (GET /v2/journeys/{id}/runs)."""
        return self._transport.request(
            "GET",
            "/journeys/{id}/runs",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def test(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Queue a journey dry-run (POST /v2/journeys/{id}/test)."""
        return self._transport.request(
            "POST",
            "/journeys/{id}/test",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_catalog(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get the journey node catalog (GET /v2/journeys/catalog)."""
        return self._transport.request(
            "GET",
            "/journeys/catalog",
            params=params,
            options=options,
        )


class AsyncJourneysResource(AsyncResource):
    """Asynchronous gigstack API v2 Journeys resource (11 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List journeys (GET /v2/journeys)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/journeys",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a draft journey (POST /v2/journeys)."""
        return await self._transport.request(
            "POST",
            "/journeys",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete a draft or archived journey (DELETE /v2/journeys/{id})."""
        return await self._transport.request(
            "DELETE",
            "/journeys/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a journey (GET /v2/journeys/{id})."""
        return await self._transport.request(
            "GET",
            "/journeys/{id}",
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
        """Update a journey draft (PUT /v2/journeys/{id})."""
        return await self._transport.request(
            "PUT",
            "/journeys/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def clone(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Clone a journey (POST /v2/journeys/{id}/clone)."""
        return await self._transport.request(
            "POST",
            "/journeys/{id}/clone",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def pause(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Pause a journey (POST /v2/journeys/{id}/pause)."""
        return await self._transport.request(
            "POST",
            "/journeys/{id}/pause",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def publish(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Publish a journey (POST /v2/journeys/{id}/publish)."""
        return await self._transport.request(
            "POST",
            "/journeys/{id}/publish",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def list_runs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List the latest journey runs (GET /v2/journeys/{id}/runs)."""
        return await self._transport.request(
            "GET",
            "/journeys/{id}/runs",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def test(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Queue a journey dry-run (POST /v2/journeys/{id}/test)."""
        return await self._transport.request(
            "POST",
            "/journeys/{id}/test",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_catalog(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get the journey node catalog (GET /v2/journeys/catalog)."""
        return await self._transport.request(
            "GET",
            "/journeys/catalog",
            params=params,
            options=options,
        )
