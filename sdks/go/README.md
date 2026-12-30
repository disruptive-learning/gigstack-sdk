# gigstack Go SDK

Official Go SDK for the [gigstack](https://gigstack.io) API v2 (`https://api.gigstack.io/v2`).

- **Zero external dependencies** — pure Go standard library (`net/http`, `context`, `crypto/hmac`, `crypto/sha256`, `crypto/subtle`, `mime/multipart`, `encoding/json`, `encoding/base64`, `net/url`).
- **100% API v2 parity** — all **378** public endpoints across **30** resource namespaces.
- **Automatic pagination** — generic `Page[T]` and `PageIterator[T]` (`*AutoPaging`) supporting all four API v2 pagination styles (`next`, `cursor`, `page`, `starting_after`).
- **Typed error hierarchy** — 11 error types compatible with `errors.As` and a 5-shape wire error parser.
- **Webhook verification** — constant-time HMAC-SHA256 verification for both standard Svix-style headers (`Webhook-Signature`) and legacy `X-Gigstack-Signature` headers.
- **Files & binaries** — multipart uploads for all 8 upload endpoints and binary PDF/XML/ZIP download helpers.
- **Security by default** — HTTPS-only enforcement (`http://` allowed only on `localhost`, `127.0.0.1`, `[::1]`), HTTP redirects disabled to protect Bearer credentials, and strict path-parameter traversal validation.

## Installation

Requires **Go 1.22** or newer:

```bash
go get github.com/disruptive-learning/gigstack-sdk/sdks/go
```

## Quick Start

```go
package main

import (
	"context"
	"fmt"
	"log"
	"os"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func main() {
	client, err := gigstack.NewClient(
		gigstack.WithAPIKey(os.Getenv("GIGSTACK_API_KEY")),
	)
	if err != nil {
		log.Fatal(err)
	}

	ctx := context.Background()

	// Create a client (customer)
	created, err := client.Clients.Create(ctx, gigstack.Params{
		"name":       "Acme MX",
		"email":      "billing@acme.mx",
		"tax_id":     "XAXX010101000",
		"tax_system": "601",
		"address": gigstack.Params{
			"zip": "06600",
		},
	})
	if err != nil {
		log.Fatal(err)
	}

	customer, err := gigstack.Decode[gigstack.Customer](created)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("Created client: %s (%s)\n", customer.ID, customer.Name)
}
```

## Configuration & Environment Variables

`NewClient` reads the following environment variables automatically when options are omitted:

| Option | Environment Variable | Default |
| --- | --- | --- |
| `WithAPIKey(key)` | `GIGSTACK_API_KEY` | *(optional at init; required for Bearer endpoints)* |
| `WithBaseURL(url)` | `GIGSTACK_BASE_URL` | `https://api.gigstack.io/v2` |
| `WithTeam(teamID)` | `GIGSTACK_TEAM` | `""` |
| `WithTimeout(d)` | — | `60s` |
| `WithMaxRetries(n)` | — | `2` (reads only by default) |
| `WithHeaders(m)` | — | `nil` |
| `WithHTTPClient(hc)` | — | `&http.Client{}` (redirects disabled) |
| `WithSleep(fn)` | — | `time.NewTimer` |

### Live Mode vs. Test Mode

In gigstack API v2, live mode and test mode share the same production base URL (`https://api.gigstack.io/v2`). Mode is bound server-side to your API key (`livemode: true` vs `livemode: false`).

Public and OAuth 2.0 endpoints (`/v2/*/health`, `/v2/pricing`, `/v2/auth/sandbox*`, `/v2/oauth2/*`) can be called without configuring an API key. Calling a Bearer-authenticated endpoint without an API key returns `*gigstack.AuthenticationError` client-side.

## Multi-Team Access (gigstack Connect)

Configure a default connected team on the client or override it per request:

```go
// Client-wide default team (?team=team_connected_123)
client, err := gigstack.NewClient(
	gigstack.WithAPIKey(apiKey),
	gigstack.WithTeam("team_connected_123"),
)

// Or override on a single request
page, err := client.Invoices.ListIncome(
	ctx,
	gigstack.Params{"limit": 20},
	gigstack.WithRequestTeam("team_other_456"),
)
```

If conflicting `team` values are supplied across options, query parameters, or request body, the SDK rejects the request client-side with `*gigstack.ValidationError`.

## Auto-Pagination

All **40** paginated endpoints return `*gigstack.Page[gigstack.Object]` preserving top-level metadata (`HasMore`, `Next`, `NextCursor`, `TotalResults`, `Found`, `Page`, `PerPage`, `Meta`) and expose a matching `*AutoPaging` iterator:

```go
iter := client.Invoices.ListIncomeAutoPaging(ctx, gigstack.Params{
	"limit":   50,
	"created": gigstack.Params{"gte": 1735689600},
})

for iter.Next() {
	inv := iter.Current()
	fmt.Println(inv.String("id"), inv.Float("total"))
}
if err := iter.Err(); err != nil {
	log.Fatal(err)
}
```

## Error Handling

Every SDK error wraps `*gigstack.Error` and matches concrete types via `errors.As`:

```go
_, err := client.Invoices.Retrieve(ctx, "inv_missing")
if err != nil {
	var notFound *gigstack.NotFoundError
	var rateLimit *gigstack.RateLimitError
	var base *gigstack.Error

	switch {
	case errors.As(err, &notFound):
		fmt.Println("Invoice not found:", notFound.Message)
	case errors.As(err, &rateLimit):
		fmt.Printf("Rate limited (retryable=%v, code=%s)\n", rateLimit.Retryable, rateLimit.Code)
	case errors.As(err, &base):
		fmt.Printf("API error %d [%s]: %s\n", base.StatusCode, base.Code, base.Message)
	}
}
```

Typed errors: `*AuthenticationError`, `*PermissionError`, `*NotFoundError`, `*ValidationError`, `*ConflictError`, `*LockedError`, `*RateLimitError`, `*APIError`, `*TimeoutError`, `*ConnectionError`, `*WebhookSignatureError`.

## Safe Retries & Idempotency

- `GET` and `HEAD` requests automatically retry transient connection errors, `500`/`502`/`503`/`504`, and transient `429` responses (skipping non-transient quota codes `credit_limit`, `test_stamp_limit`, `daily_limit_exceeded`).
- Write requests (`POST`, `PUT`, `PATCH`, `DELETE`) are **never retried by default** to prevent duplicate CFDI stamps or duplicate payments.
- To opt into retrying a write on transient `429`/`502`/`503`/`504`, supply **both** `WithRetryWrites(true)` and `WithIdempotencyKey(...)`:

```go
res, err := client.Invoices.CreateIncomeBatch(
	ctx,
	payload,
	gigstack.WithIdempotencyKey("batch:2026-12-30.001"),
	gigstack.WithRetryWrites(true),
)
```

## Webhook Signature Verification

The SDK supports both gigstack webhook signing schemes using constant-time HMAC-SHA256 comparison:

```go
func handleWebhook(w http.ResponseWriter, r *http.Request) {
	body, err := io.ReadAll(r.Body)
	if err != nil {
		http.Error(w, "read error", http.StatusBadRequest)
		return
	}

	// Pass the COMPLETE signing secret including the "whsec_" prefix.
	event, err := gigstack.ConstructEvent(body, r.Header, os.Getenv("GIGSTACK_WEBHOOK_SECRET"))
	if err != nil {
		http.Error(w, "invalid signature", http.StatusUnauthorized)
		return
	}

	fmt.Printf("Verified webhook event: %s (%s)\n", event.EventName(), event.ID)
	w.WriteHeader(http.StatusOK)
}
```

## Binary Downloads & Multipart Uploads

### Downloading PDF, XML, and ZIP Files

```go
pdf, err := client.Invoices.DownloadPDF(ctx, "inv_123")
xmlFile, err := client.Invoices.DownloadXML(ctx, "inv_123")
urls, err := client.Invoices.GetDownloadURLs(ctx, "inv_123")

retPDF, err := client.Retentions.DownloadPDF(ctx, "ret_123")
payrollXML, err := client.Payroll.DownloadXML(ctx, "pay_123")
pkgZIP, err := client.SatBulkDownload.DownloadPackageZIP(ctx, "pkg_123")
satPDF, err := client.SatBulkDownload.DownloadSatPDF(ctx, "12345678-1234-1234-1234-1234567890ab")
```

### Multipart Uploads

```go
logoBytes, _ := os.ReadFile("logo.png")
_, err := client.Branding.UploadLogo(ctx, "team_123", gigstack.Params{
	"file": gigstack.FileUpload{
		Filename:    "logo.png",
		Content:     logoBytes,
		ContentType: "image/png",
	},
})
```

## Inspecting Full Envelopes (`RawRequest`)

For endpoints that return top-level sibling keys alongside `data` (such as `operation` on `POST /v2/webhooks`), call `client.RawRequest`:

```go
raw, err := client.RawRequest(ctx, http.MethodPost, "/webhooks", payload)
```

## Resource Reference (30 Resources, 378 Endpoints)

| Client Field | Resource Group | Endpoints |
| --- | --- | ---: |
| `client.AccountApprovals` | Account approvals | 7 |
| `client.APIKeys` | API keys & scoped API keys | 12 |
| `client.Auth` | Auth & agent sandbox | 4 |
| `client.Billing` | Billing & subscriptions | 16 |
| `client.Branding` | Team branding & portal | 7 |
| `client.Clients` | Clients (customers) | 14 |
| `client.Documents` | Documents | 8 |
| `client.EmailDomain` | Custom email domains | 7 |
| `client.FiscalHandoff` | Fiscal handoff | 5 |
| `client.GoogleSheets` | Google Sheets sync | 12 |
| `client.Integrations` | Stripe, Airtable, NetSuite, Zettle | 38 |
| `client.Invoices` | CFDI income, egress, payment, transfer, drafts & batches | 35 |
| `client.JourneyGroups` | Journey groups | 8 |
| `client.Journeys` | Journeys | 11 |
| `client.OAuth2` | OAuth 2.0 PKCE | 7 |
| `client.Payments` | Payments, links & reminders | 30 |
| `client.Payroll` | CFDI payroll receipts | 5 |
| `client.PlatformPayouts` | Platform payouts | 5 |
| `client.Pricing` | Public pricing | 1 |
| `client.ProviderSetup` | Provider setup | 4 |
| `client.Receipts` | Receipts | 10 |
| `client.Retentions` | CFDI retentions | 6 |
| `client.SatBulkDownload` | SAT bulk download & FIEL | 30 |
| `client.SatCatalogs` | SAT product & unit key catalogs | 3 |
| `client.SatLists` | SAT 69-B lists | 3 |
| `client.Services` | Services & products | 6 |
| `client.Teams` | Teams, series, members, vendors, API logs | 44 |
| `client.Users` | Users & password reset | 14 |
| `client.Webhooks` | Webhooks & delivery logs | 13 |
| `client.YourAccount` | Profile, MCP tokens & notifications | 13 |

## Documentation & Support

- API Reference & Guides: [https://docs.gigstack.io](https://docs.gigstack.io)
- Go Package Reference: `pkg.go.dev/github.com/disruptive-learning/gigstack-sdk/sdks/go`
- License: MIT
