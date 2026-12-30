# `@gigstack/sdk`

Official TypeScript and JavaScript SDK for the [gigstack API v2](https://docs.gigstack.io) — covering all **378** public endpoints across **30** resource modules with **0 runtime dependencies**.

- **Zero runtime dependencies**: built on standard Web `fetch`, `FormData`, `Blob`, and pure TypeScript HMAC-SHA256. Runs in Node 18+, Bun, Deno, Cloudflare Workers, and Edge runtimes.
- **Dual ESM + CJS + full TypeScript types**: ships native ESM (`dist/index.js`), CommonJS (`dist/index.cjs`), and complete `.d.ts` / `.d.cts` declarations.
- **100% API v2 coverage**: all 378 operations across 30 resources, verified dynamically against `spec/sdk-operations.json`.
- **Safe by default**: HTTPS-only transport (HTTP allowed strictly on `localhost`/`127.0.0.1`/`[::1]`), redirects disabled (`redirect: "error"`), strict path-parameter traversal guards, safe read-only retries, and automatic HTTP 200 `{ success: false }` error detection.

## Installation

```bash
npm install @gigstack/sdk
```

Requirements: Node.js 18+ (or any runtime with Web `fetch` and `FormData`).

## Quickstart

```ts
import { Gigstack } from "@gigstack/sdk";

const client = new Gigstack({
  apiKey: process.env.GIGSTACK_API_KEY,
});

// Create a client
const customer = await client.clients.create({
  name: "Acme Mexico",
  legal_name: "ACME MEXICO SA DE CV",
  email: "facturacion@acme.mx",
  tax_id: "XAXX010101000",
  tax_system: "601",
  use: "G03",
  address: { zip: "06600", country: "MEX" },
});

// Stamp a CFDI 4.0 income invoice
const invoice = await client.invoices.createIncome({
  client: customer.id,
  currency: "MXN",
  use: "G03",
  payment_form: "03",
  payment_method: "PUE",
  idempotency_key: "inv_order_2026_0001",
  items: [
    {
      description: "Cloud Platform Subscription",
      product_key: "81112100",
      unit_key: "E48",
      quantity: 1,
      unit_price: 1500,
      taxes: [{ type: "IVA", rate: 0.16 }],
    },
  ],
});

console.log("Stamped CFDI UUID:", invoice.uuid);
```

## Configuration & Authentication

The client reads `GIGSTACK_API_KEY`, `GIGSTACK_BASE_URL`, and `GIGSTACK_TEAM` automatically when omitted:

```ts
import { Gigstack } from "@gigstack/sdk";

const client = new Gigstack({
  apiKey: process.env.GIGSTACK_API_KEY, // optional for public & OAuth 2.0 endpoints
  baseUrl: "https://api.gigstack.io/v2", // default
  timeoutMs: 60_000, // default 60s; increase up to 540_000ms for large stamping/payout runs
  maxRetries: 2, // safe GET/HEAD retries only by default
  team: process.env.GIGSTACK_TEAM, // optional default gigstack Connect target team (?team=)
});
```

- **Test mode vs. live mode**: both use `https://api.gigstack.io/v2`. Mode is bound server-side to your API key.
- **Public & OAuth 2.0 endpoints**: constructing `new Gigstack()` without an `apiKey` lets you call public endpoints (`auth.health`, `auth.createSandbox`, `pricing.get`, `oauth2.*`). Calling an authenticated endpoint without a key throws `AuthenticationError` client-side before sending any network request.

## gigstack Connect (`?team=`)

Scope requests to a connected sub-account team globally or per request:

```ts
const page = await client.invoices.listIncome(
  { limit: 25 },
  { team: "team_connected_123" },
);
```

If a conflicting `team` is passed in both request options and query/body parameters, the SDK rejects the request client-side with `ValidationError`.

## Auto-Pagination (All 4 API v2 Styles)

All 40 paginated endpoints return a `Page<T>` (preserving top-level metadata such as `hasMore`, `next`, `nextCursor`, `totalResults`, `found`, `page`, and `perPage`) and expose a companion `*AutoPaging` async iterator supporting all 4 API v2 pagination styles (`next`, `cursor`, `page`, and `starting_after`):

```ts
// Stream clients across pages using `for await`
for await (const c of client.clients.listAutoPaging({ limit: 50 })) {
  console.log(c.id, c.email);
}

// Or collect up to 200 SAT catalog entries into an array
const products = await client.satCatalogs
  .searchProductKeysAutoPaging({ q: "software", limit: 50 })
  .toArray(200);
```

## Binary PDF, XML & ZIP Downloads

First-class helpers decode base64 file payloads (and raw `application/xml` responses for payroll) directly into `BinaryFile` (`{ data: Uint8Array, filename, contentType }`):

```ts
import { writeFile } from "node:fs/promises";

const pdf = await client.invoices.downloadPdf("inv_123");
await writeFile(pdf.filename, pdf.data);

const xml = await client.invoices.downloadXml("inv_123");
const signedUrls = await client.invoices.getDownloadUrls("inv_123");

// Retentions, payroll (raw XML or JSON base64), and SAT bulk downloads
const retPdf = await client.retentions.downloadPdf("ret_123");
const payrollXml = await client.payroll.downloadXml("pay_123");
const satZip = await client.satBulkDownload.downloadPackageZip("pkg_123");
const satPdf = await client.satBulkDownload.downloadSatPdf("12345678-1234-1234-1234-1234567890ab");
```

## Multipart File Uploads

Pass a `FileUpload` object (`{ filename, content, contentType? }`) to any of the 8 multipart endpoints:

```ts
import { readFile } from "node:fs/promises";

await client.branding.uploadLogo("team_123", {
  file: {
    filename: "logo.png",
    content: await readFile("./logo.png"),
    contentType: "image/png",
  },
});

await client.teams.connectSat("team_123", {
  cert: { filename: "csd.cer", content: await readFile("./csd.cer") },
  key: { filename: "csd.key", content: await readFile("./csd.key") },
  keyPass: process.env.CSD_PASSWORD!,
});
```

## Webhook Signature Verification

Supports **both** gigstack webhook signing schemes with constant-time HMAC-SHA256 comparison:

- **Scheme A (Standard / Svix-style)**: `Webhook-Id`, `Webhook-Timestamp`, `Webhook-Signature` using the **complete** UTF-8 `whsec_...` secret string (including `whsec_`).
- **Scheme B (Legacy SAT & batch events)**: `X-Gigstack-Signature: sha256=<hex>`.

```ts
import { constructEvent, WebhookSignatureError } from "@gigstack/sdk";

export async function handleWebhook(rawBody: string, headers: Headers) {
  try {
    const event = constructEvent(rawBody, headers, process.env.GIGSTACK_WEBHOOK_SECRET!, {
      toleranceSeconds: 300,
    });
    console.log("Verified event:", event.type ?? event.event, event.id);
  } catch (err) {
    if (err instanceof WebhookSignatureError) {
      return new Response("Invalid webhook signature", { status: 400 });
    }
    throw err;
  }
}
```

You can also call `verifySignature`, `verifyStandardSignature`, `verifyLegacySignature`, or `constructEvent` via `Gigstack.webhooks.*` or `client.webhooks.*`.

## Error Handling & Safe Retries

All 5 API v2 wire error shapes (and HTTP 200 `{ success: false }` responses) are normalized into a typed hierarchy rooted at `GigstackError`:

| Error Class | Trigger |
| --- | --- |
| `AuthenticationError` | HTTP `401` or missing API key on a bearer endpoint |
| `PermissionError` | HTTP `403` (revoked key, plan gate, livemode mismatch, Connect permission) |
| `NotFoundError` | HTTP `404` |
| `ValidationError` | HTTP `400` / `422` or client-side URL/path/idempotency/team validation failure |
| `ConflictError` | HTTP `409` (stale revision/generation, idempotency conflict, cost mismatch) |
| `LockedError` | HTTP `423` (frozen team pending deletion) |
| `RateLimitError` | HTTP `429` (`retryAfter` seconds + `retryable` flag distinguishing transient vs. quota codes) |
| `ApiError` | HTTP `5xx`, `410`/`412`/`413`/`428`, or HTTP `200` with `{ success: false }` |
| `TimeoutError` | Request timeout (`outcome: "not_received" | "unknown"`) |
| `ConnectionError` | Network/DNS/TLS failure or blocked HTTP redirect |
| `WebhookSignatureError` | Missing webhook headers, invalid HMAC, or timestamp replay |

- **Reads (`GET`/`HEAD`)** auto-retry transient network failures, `500`/`502`/`503`/`504`, and transient `429` responses (skipping non-transient quotas `credit_limit`, `test_stamp_limit`, `daily_limit_exceeded`).
- **Writes (`POST`/`PUT`/`PATCH`/`DELETE`)** are **never** retried automatically unless you explicitly pass both `{ retryWrites: true, idempotencyKey: "..." }`.
- Use `client.rawRequest(...)` whenever you need raw HTTP status, response headers, or full un-unwrapped envelopes (such as top-level `operation` receipts).

## Resource Reference (30 Resources, 378 Endpoints)

| Namespace | Operations | Description |
| --- | ---: | --- |
| `client.accountApprovals` | 7 | Account approvals & account invitations |
| `client.apiKeys` | 12 | API credentials & scoped API keys |
| `client.auth` | 4 | Auth health & agent sandbox onboarding |
| `client.billing` | 16 | Plans, checkout, upgrades, portal, billing operations |
| `client.branding` | 7 | Team brand settings, voice analysis, logo upload, customer portal |
| `client.clients` | 14 | Customers, CSF upload, support documents, search |
| `client.documents` | 8 | Compliance document storage & entity linking |
| `client.emailDomain` | 7 | Custom sender domain verification & operations |
| `client.fiscalHandoff` | 5 | Fiscal onboarding handoff flows |
| `client.googleSheets` | 12 | Google Sheets sync integrations |
| `client.integrations` | 38 | Stripe, Airtable, NetSuite, Zettle integrations |
| `client.invoices` | 35 | CFDI income, egress, drafts, payment complements, transfers, batches, downloads |
| `client.journeyGroups` | 8 | Automation journey groups & revisions |
| `client.journeys` | 11 | Automation journeys, runs, cloning & testing |
| `client.oauth2` | 7 | OAuth 2.0 PKCE authorize, token, refresh & revoke |
| `client.payments` | 30 | Payments, payment links, reminders, batches & refunds |
| `client.payroll` | 5 | CFDI payroll receipts, calculation & XML downloads |
| `client.platformPayouts` | 5 | Platform payout runs, movements & confirmations |
| `client.pricing` | 1 | Public gigstack pricing catalog |
| `client.providerSetup` | 4 | External provider setup sessions |
| `client.receipts` | 10 | Payment receipts, stamping & search |
| `client.retentions` | 6 | CFDI retentions & PDF/XML downloads |
| `client.satBulkDownload` | 30 | SAT FIEL/CIEC setup, bulk downloads, packages, sync & SAT PDFs |
| `client.satCatalogs` | 3 | SAT product & unit key catalog search |
| `client.satLists` | 3 | SAT 69-B / EFOS & 32-D opinion checks |
| `client.services` | 6 | Reusable invoicing products & services |
| `client.teams` | 44 | Teams, CSD/SAT connection, series, members, invitations, API logs, vendors |
| `client.users` | 14 | Users & password-reset operations |
| `client.webhooks` | 13 | Webhook endpoints, deliveries, retries, testing & signature verification |
| `client.yourAccount` | 13 | Current user profile, MCP tokens & notifications |

## Documentation & License

- Full API reference: [https://docs.gigstack.io](https://docs.gigstack.io)
- Source repository: [https://github.com/disruptive-learning/gigstack-sdk](https://github.com/disruptive-learning/gigstack-sdk)
- License: MIT
