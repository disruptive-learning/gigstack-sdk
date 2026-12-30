"""Basic synchronous gigstack SDK example."""

from __future__ import annotations

import os

from gigstack import Gigstack, GigstackError


def main() -> None:
    api_key = os.environ.get("GIGSTACK_API_KEY")
    with Gigstack(api_key=api_key) as client:
        # Unauthenticated health probe
        print("Auth health:", client.auth.health())

        if not api_key:
            print("Set GIGSTACK_API_KEY to list clients.")
            return

        try:
            page = client.clients.list({"limit": 5})
            print(f"Fetched {len(page)} clients (has_more={page.has_more})")
            for customer in page:
                print("-", customer.get("id"), customer.get("name"))
        except GigstackError as exc:
            print(f"API error ({exc.status_code}, {exc.code}): {exc.message}")


if __name__ == "__main__":
    main()
