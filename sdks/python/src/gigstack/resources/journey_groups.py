from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class JourneyGroupsResource(SyncResource):
    """Synchronous gigstack API v2 Journey groups resource (8 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List journey groups (GET /v2/journey-groups)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/journey-groups",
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
        """Create a journey group (POST /v2/journey-groups)."""
        return self._transport.request(
            "POST",
            "/journey-groups",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a journey group (GET /v2/journey-groups/{id})."""
        return self._transport.request(
            "GET",
            "/journey-groups/{id}",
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
        """Update the final membership of a journey group (PUT /v2/journey-groups/{id})."""
        return self._transport.request(
            "PUT",
            "/journey-groups/{id}",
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
        """Clone a journey group (POST /v2/journey-groups/{id}/clone)."""
        return self._transport.request(
            "POST",
            "/journey-groups/{id}/clone",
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
        """Pause journeys in a group (POST /v2/journey-groups/{id}/pause)."""
        return self._transport.request(
            "POST",
            "/journey-groups/{id}/pause",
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
        """Publish journeys in a group (POST /v2/journey-groups/{id}/publish)."""
        return self._transport.request(
            "POST",
            "/journey-groups/{id}/publish",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def revert(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revert the latest group edit (POST /v2/journey-groups/{id}/revert)."""
        return self._transport.request(
            "POST",
            "/journey-groups/{id}/revert",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )


class AsyncJourneyGroupsResource(AsyncResource):
    """Asynchronous gigstack API v2 Journey groups resource (8 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List journey groups (GET /v2/journey-groups)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/journey-groups",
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
        """Create a journey group (POST /v2/journey-groups)."""
        return await self._transport.request(
            "POST",
            "/journey-groups",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a journey group (GET /v2/journey-groups/{id})."""
        return await self._transport.request(
            "GET",
            "/journey-groups/{id}",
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
        """Update the final membership of a journey group (PUT /v2/journey-groups/{id})."""
        return await self._transport.request(
            "PUT",
            "/journey-groups/{id}",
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
        """Clone a journey group (POST /v2/journey-groups/{id}/clone)."""
        return await self._transport.request(
            "POST",
            "/journey-groups/{id}/clone",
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
        """Pause journeys in a group (POST /v2/journey-groups/{id}/pause)."""
        return await self._transport.request(
            "POST",
            "/journey-groups/{id}/pause",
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
        """Publish journeys in a group (POST /v2/journey-groups/{id}/publish)."""
        return await self._transport.request(
            "POST",
            "/journey-groups/{id}/publish",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def revert(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revert the latest group edit (POST /v2/journey-groups/{id}/revert)."""
        return await self._transport.request(
            "POST",
            "/journey-groups/{id}/revert",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )
