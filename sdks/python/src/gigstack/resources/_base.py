from __future__ import annotations

from .._http import AsyncTransport, SyncTransport


class SyncResource:
    """Base class for synchronous gigstack API v2 resource namespaces."""

    def __init__(self, transport: SyncTransport) -> None:
        self._transport = transport


class AsyncResource:
    """Base class for asynchronous gigstack API v2 resource namespaces."""

    def __init__(self, transport: AsyncTransport) -> None:
        self._transport = transport
