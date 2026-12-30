# gigstack Python SDK

Official Python SDK for the **gigstack API v2** — covering all **378** public endpoints across **30** resource modules, with both synchronous (`Gigstack`) and asynchronous (`AsyncGigstack`) clients, typed errors, auto-pagination across all 4 pagination styles, webhook signature verification, binary document downloads, and multipart file uploads.

- **Package:** `gigstack` on PyPI
- **Python:** `>= 3.9` (PEP 561 typed with `py.typed`)
- **Runtime dependencies:** only `httpx` (`>=0.27.0,<1.0.0`)
- **Documentation:** [docs.gigstack.io](https://docs.gigstack.io)
- **Repository:** [github.com/disruptive-learning/gigstack-sdk](https://github.com/disruptive-learning/gigstack-sdk)

## Installation

```bash
pip install gigstack
```

Or with `uv`:

```bash
uv add gigstack
```

## Quickstart

### Synchronous client

```python
from gigstack import Gigstack

with Gigstack(api_key="your_api_key") as client:
    customer = client.clients.create(
        {
            "name": "Acme Mexico S.A. de C.V.",
            "tax_id": "XAXX010101000",
            "tax_system": "601",
            "email": "billing@acme.mx",
            "address": {"zip": "06600"},
        }
    )
    print(customer["id"])
```

### Asynchronous client

```python
import asyncio
from gigstack import AsyncGigstack


async def main() -> None:
    async with AsyncGigstack(api_key="your_api_key") as client:
        page = await client.invoices.list_income({"limit": 10})
        for invoice in page:
            print(invoice["id"], invoice.get("total"))


asyncio.run(main())
```

## Configuration & authentication

The client reads environment variables automatically when arguments are omitted:

| Argument | Environment Variable | Default |
| --- | --- | --- |
| `api_key` | `GIGSTACK_API_KEY` | `None` (required for bearer endpoints; public/OAuth2 calls work without a key) |
| `base_url` | `GIGSTACK_BASE_URL` | `https://api.gigstack.io/v2` |
| `team` | `GIGSTACK_TEAM` | `None` |
| `timeout` | — | `60.0` seconds |
| `max_retries` | — | `2` (safe `GET`/`HEAD` retries only by default) |

- **Live mode vs. test mode:** Both live and test API keys use `https://api.gigstack.io/v2`. Mode is bound server-side to the key.
- **Transport security:** Only `https://` URLs are permitted (plus `http://` strictly on `localhost`, `127.0.0.1`, or `[::1]`). HTTP redirects are blocked (`follow_redirects=False`) so `Authorization` headers can never leak cross-origin, and path parameters are validated against traversal sequences.

## Multi-team access (gigstack Connect)

Pass a default `team` on the client or override per request via `RequestOptions`:

```python
from gigstack import Gigstack, RequestOptions

with Gigstack(api_key="master_api_key", team="team_default") as client:
    # Uses ?team=team_default
    default_clients = client.clients.list()

    # Override for a single call (?team=team_connected)
    connected_clients = client.clients.list(
        options=RequestOptions(team="team_connected")
    )
```

Conflicting `team` values between `RequestOptions`/client config and explicit query/body parameters are rejected client-side with `ValidationError`.

## Per-request options & idempotency

```python
from gigstack import Gigstack, RequestOptions

with Gigstack(api_key="your_api_key") as client:
    batch = client.invoices.create_income_batch(
        {"invoices": [...]},
        options=RequestOptions(
            idempotency_key="batch-2026-12-30-001",
            timeout=120.0,
            retry_writes=True,  # Opt-in write retry ONLY when idempotency_key is set
        ),
    )
```

For inspecting raw status codes, headers, or top-level sibling fields (such as `operation` on `POST /v2/webhooks`), call `client.raw_request(...)`.

## Auto-pagination

All 40 paginated endpoints return a `Page` object preserving top-level pagination metadata (`has_more`, `next`, `next_cursor`, `total_results`, `found`, `page`, `per_page`) and provide a companion `*_auto_paging` iterator across all 4 gigstack pagination styles (`next`, `cursor`, `page`, `starting_after`):

```python
from gigstack import Gigstack

with Gigstack(api_key="your_api_key") as client:
    # Synchronous auto-pagination
    for invoice in client.invoices.list_income_auto_paging({"limit": 50}):
        print(invoice["id"])
```

```python
from gigstack import AsyncGigstack

async with AsyncGigstack(api_key="your_api_key") as client:
    # Asynchronous auto-pagination
    async for webhook in client.webhooks.list_auto_paging({"limit": 20}):
        print(webhook["id"])
```

## Webhook signature verification

Supports both **Scheme A** (standard `Webhook-Id` / `Webhook-Timestamp` / `Webhook-Signature` using the complete UTF-8 `whsec_...` secret) and **Scheme B** (legacy `X-Gigstack-Signature: sha256=<hex>` for SAT & batch completion events):

```python
from gigstack import WebhookSignatureError, construct_event

try:
    event = construct_event(
        payload=request_body_bytes,
        headers=request_headers,
        secret="whsec_your_signing_secret",
        tolerance=300,
    )
    print(event.get("type") or event.get("event"))
except WebhookSignatureError as err:
    print("Invalid webhook signature:", err.message)
```

You can also call `verify_signature`, `verify_standard_signature`, or `verify_legacy_signature` directly.

## Binary PDF / XML / ZIP downloads

```python
from gigstack import Gigstack

with Gigstack(api_key="your_api_key") as client:
    pdf = client.invoices.download_pdf("inv_123")
    pdf.save("invoice.pdf")

    xml = client.invoices.download_xml("inv_123")
    urls = client.invoices.get_download_urls("inv_123")

    ret_pdf = client.retentions.download_pdf("ret_123")
    ret_xml = client.retentions.download_xml("ret_123")

    payroll_xml = client.payroll.download_xml("pay_123", raw=True)

    pkg_zip = client.sat_bulk_download.download_package_zip("pkg_123")
    sat_pdf = client.sat_bulk_download.download_sat_pdf("12345678-1234-1234-1234-1234567890ab")
```

## Multipart file uploads

```python
from gigstack import FileUpload, Gigstack

with Gigstack(api_key="your_api_key") as client:
    client.clients.upload_support_document(
        "cli_123",
        file=FileUpload("csf.pdf", open("csf.pdf", "rb").read(), "application/pdf"),
        document_type="csf",
        name="Constancia de Situacion Fiscal",
    )
```

## Error handling

All API and client errors inherit from `GigstackError`:

- `AuthenticationError` (HTTP `401` or missing API key)
- `PermissionError` (HTTP `403`)
- `NotFoundError` (HTTP `404`)
- `ValidationError` (HTTP `400`, `422`, or client-side validation)
- `ConflictError` (HTTP `409`)
- `LockedError` (HTTP `423`)
- `RateLimitError` (HTTP `429`, with `retry_after` and `retryable`)
- `ApiError` (HTTP `5xx`, HTTP `200` with `{"success": false}`, and other statuses)
- `TimeoutError` (with `outcome`: `"not_received"` or `"unknown"`)
- `ConnectionError` (network errors or blocked HTTP redirects)
- `WebhookSignatureError` (webhook signature / replay failures)

## Resource modules (30 resources, 378 endpoints)

| Attribute | Endpoints | Description |
| --- | ---: | --- |
| `client.account_approvals` | 7 | Account approvals & invitations |
| `client.api_keys` | 12 | API keys & scoped API keys |
| `client.auth` | 4 | Auth health & agent sandbox |
| `client.billing` | 16 | Plans, checkout, fiscal billing & operations |
| `client.branding` | 7 | Brand voice, logo uploads & customer portal |
| `client.clients` | 14 | Customers, search, CSF & support documents |
| `client.documents` | 8 | Document records & linking |
| `client.email_domain` | 7 | Custom email domains & validation |
| `client.fiscal_handoff` | 5 | Fiscal upload sessions |
| `client.google_sheets` | 12 | Google Sheets sync & templates |
| `client.integrations` | 38 | Airtable, NetSuite, Shopify, Stripe & Zettle |
| `client.invoices` | 35 | Income, egress, payment complements, transfers, drafts & batches |
| `client.journey_groups` | 8 | Journey groups |
| `client.journeys` | 11 | Automated billing journeys |
| `client.oauth2` | 7 | OAuth 2.0 PKCE authorize, token, refresh & revoke |
| `client.payments` | 30 | Payments, payment links, reminders & batches |
| `client.payroll` | 5 | CFDI payroll receipts & raw XML downloads |
| `client.platform_payouts` | 5 | Platform payout runs & movements |
| `client.pricing` | 1 | Public pricing catalog |
| `client.provider_setup` | 4 | Integration provider setup sessions |
| `client.receipts` | 10 | Sales receipts & stamping |
| `client.retentions` | 6 | CFDI retentions & PDF/XML downloads |
| `client.sat_bulk_download` | 30 | SAT FIEL/CIEC, bulk downloads, packages & previews |
| `client.sat_catalogs` | 3 | SAT product & unit key catalogs |
| `client.sat_lists` | 3 | SAT 69-B / compliance lists |
| `client.services` | 6 | Products & services catalog |
| `client.teams` | 44 | Teams, series, members, invitations, portals & API logs |
| `client.users` | 14 | Users, login links & password resets |
| `client.webhooks` | 13 | Webhook endpoints, deliveries & retries |
| `client.your_account` | 13 | Current user profile, MCP tokens & notifications |

## License

MIT — see [LICENSE](../../LICENSE).
