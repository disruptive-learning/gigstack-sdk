"""Asynchronous gigstack SDK example with auto-pagination."""

from __future__ import annotations

import asyncio
import os

from gigstack import AsyncGigstack


async def main() -> None:
    api_key = os.environ.get("GIGSTACK_API_KEY")
    async with AsyncGigstack(api_key=api_key) as client:
        health = await client.invoices.health()
        print("Invoices health:", health)

        if not api_key:
            print("Set GIGSTACK_API_KEY to stream invoices.")
            return

        count = 0
        async for invoice in client.invoices.list_income_auto_paging({"limit": 25}):
            print(invoice.get("id"), invoice.get("total"))
            count += 1
            if count >= 50:
                break


if __name__ == "__main__":
    asyncio.run(main())
