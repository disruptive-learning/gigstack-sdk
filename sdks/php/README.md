# gigstack PHP SDK

Official zero-dependency PHP SDK for the **gigstack API v2** — covering all **378 endpoints across 30 resources** with full support for CFDI 4.0 invoicing, payments, receipts, retentions, payroll, SAT bulk download, gigstack Connect multi-team routing, auto-pagination, binary PDF/XML/ZIP downloads, multipart uploads, and webhook signature verification.

- **Package:** `gigstack/gigstack-php`
- **PHP Requirement:** `^8.1` (`ext-curl`, `ext-json`, **0 external Composer runtime dependencies**)
- **API Reference:** [docs.gigstack.io](https://docs.gigstack.io)
- **Repository:** [github.com/disruptive-learning/gigstack-sdk](https://github.com/disruptive-learning/gigstack-sdk)

## Installation

```bash
composer require gigstack/gigstack-php
```

## Quickstart

```php
<?php

require_once __DIR__ . '/vendor/autoload.php';

use Gigstack\GigstackClient;

// Reads GIGSTACK_API_KEY, GIGSTACK_BASE_URL, and GIGSTACK_TEAM automatically
$client = new GigstackClient(apiKey: getenv('GIGSTACK_API_KEY') ?: null);

// Create a customer
$customer = $client->clients->create([
    'name' => 'Acme Mexico SA de CV',
    'email' => 'billing@acme.mx',
    'tax_id' => 'EKU9003173C9',
    'tax_system' => '601',
    'address' => ['zip' => '06600'],
]);

// Stamp a CFDI 4.0 income invoice
$invoice = $client->invoices->createIncome([
    'client' => $customer['id'],
    'currency' => 'MXN',
    'payment_form' => '03',
    'payment_method' => 'PUE',
    'use' => 'G03',
    'items' => [
        [
            'description' => 'Consulting services',
            'product_key' => '80101500',
            'unit_key' => 'E48',
            'quantity' => 1,
            'unit_price' => 2500.00,
        ],
    ],
]);

// Download PDF & XML as raw bytes
$pdf = $client->invoices->downloadPdf($invoice['id']);
$pdf->saveTo('/tmp/' . $pdf->filename);
```

## Configuration & Authentication

| Parameter | Environment Fallback | Default | Description |
| --- | --- | --- | --- |
| `apiKey` | `GIGSTACK_API_KEY` | `null` | Bearer API key or OAuth 2.0 access token. Optional at construction so public & OAuth 2.0 endpoints work without a key; calling a bearer endpoint without a key throws `AuthenticationException` client-side. |
| `baseUrl` | `GIGSTACK_BASE_URL` | `https://api.gigstack.io/v2` | HTTPS required (`http://` allowed only on `localhost`, `127.0.0.1`, `[::1]`). Rejects credentials, query strings, and fragments. |
| `timeout` | — | `60.0` | Request timeout in seconds (up to `600.0`s for stamping / platform payouts). |
| `maxRetries` | — | `2` | Automatic retries for safe read (`GET`/`HEAD`) requests. |
| `team` | `GIGSTACK_TEAM` | `null` | Default gigstack Connect target team (`?team=`). |
| `defaultHeaders` | — | `[]` | Extra headers merged below `Authorization` and `User-Agent`. |

Test mode and live mode share the same base URL (`https://api.gigstack.io/v2`); `livemode` is bound server-side to your API key.

## gigstack Connect (`?team=`) & Per-Request Options

Use `RequestOptions` for per-request overrides:

```php
use Gigstack\RequestOptions;

// Target a connected sub-account team
$invoices = $client->invoices->listIncome(
    query: ['limit' => 20],
    options: RequestOptions::withTeam('team_connected_123'),
);

// Idempotent batch call with opt-in write retry
$batch = $client->invoices->createIncomeBatch(
    params: ['invoices' => [/* ... */]],
    options: new RequestOptions(
        idempotencyKey: 'batch-2026-12-30-001',
        timeout: 120.0,
        retryWrites: true,
    ),
);
```

> **Safety guarantees:**
> - Redirects (`3xx`) are always disabled (`CURLOPT_FOLLOWLOCATION => false`) and converted to `ConnectionException` so `Authorization` headers never leak cross-origin.
> - Writes (`POST`, `PUT`, `PATCH`, `DELETE`) are **never** retried automatically unless BOTH `retryWrites: true` AND a valid `idempotencyKey` (`^[A-Za-z0-9._:-]{8,128}$`) are provided.
> - Non-transient `429` business quotas (`credit_limit`, `test_stamp_limit`, `daily_limit_exceeded`) are never retried.
> - Conflicting `team` values between `Config`/`RequestOptions` and query/body throw `ValidationException` before sending.

## Auto-Pagination (All 4 Styles)

Every one of the **40** paginated endpoints returns a `Page` object (preserving `data`, `hasMore`, `next`, `nextCursor`, `totalResults`, `found`, `page`, `perPage`, and extra top-level metadata) and provides a matching `*AutoPaging()` generator:

```php
// 1. `next` cursor (18 endpoints)
foreach ($client->clients->listAutoPaging(['limit' => 50]) as $customer) {
    // ...
}

// 2. `cursor` / `next_cursor` (14 endpoints)
foreach ($client->webhooks->listAutoPaging(['limit' => 20]) as $webhook) {
    // ...
}

// 3. `page` search & SAT catalogs (7 endpoints)
foreach ($client->invoices->searchAutoPaging(['q' => 'XAXX010101000', 'limit' => 25]) as $invoice) {
    // ...
}

// 4. `starting_after` (1 endpoint: SAT downloaded invoices)
foreach ($client->satBulkDownload->listSatInvoicesAutoPaging(['limit' => 50]) as $satInvoice) {
    // ...
}
```

## Error Handling

All API errors are normalized across all 5 gigstack API v2 wire shapes (plus HTTP 200 `{"success": false}` responses) into a typed exception hierarchy:

- `Gigstack\Exception\GigstackException` (base: `statusCode`, `errorCode`, `details`, `rawBody`, `headers`, `requestId`)
  - `AuthenticationException` (`401` or missing API key)
  - `PermissionException` (`403`)
  - `NotFoundException` (`404`)
  - `ValidationException` (`400`, `422`, or client-side validation)
  - `ConflictException` (`409`)
  - `LockedException` (`423` — frozen team)
  - `RateLimitException` (`429` — exposes `$retryAfter` and `isRetryable()`)
  - `ApiException` (`5xx`, HTTP `200` with `success: false`, other status codes)
  - `TimeoutException` (client timeout — exposes `$outcome`)
  - `ConnectionException` (network error or blocked redirect — exposes `isRedirectBlocked()`)
  - `WebhookSignatureException` (invalid or expired webhook signature)

```php
use Gigstack\Exception\ConflictException;
use Gigstack\Exception\RateLimitException;
use Gigstack\Exception\ValidationException;

try {
    $client->invoices->createIncome($payload);
} catch (ValidationException $e) {
    // Inspect SAT/CFDI error code (e.g. CFDI40143) and details
    error_log(($e->errorCode ?? 'validation') . ': ' . $e->getMessage());
} catch (RateLimitException $e) {
    if (!$e->isRetryable()) {
        // Non-transient quota (e.g. credit_limit)
    }
} catch (ConflictException $e) {
    // Reconcile state using $e->rawBody
}
```

## Webhook Verification (Scheme A & Scheme B)

`Webhooks::verifySignature()` and `Webhooks::constructEvent()` automatically detect and verify both gigstack webhook signature schemes using constant-time `hash_equals`:

- **Scheme A (Standard Svix-style):** `Webhook-Id`, `Webhook-Timestamp`, `Webhook-Signature` (`v1,<base64>`). Uses the **complete UTF-8 secret string including `whsec_`** as the HMAC-SHA256 key, supports rotated space-separated signatures, and enforces replay tolerance (default `300` seconds).
- **Scheme B (Legacy SAT & batch events):** `X-Gigstack-Signature: sha256=<hex>` over the raw request body.

```php
use Gigstack\Webhooks;

$rawBody = file_get_contents('php://input') ?: '';
$headers = getallheaders() ?: [];

$event = Webhooks::constructEvent(
    payload: $rawBody,
    headers: $headers,
    secret: getenv('GIGSTACK_WEBHOOK_SECRET') ?: '',
    toleranceSeconds: 300,
);
```

## Binary Downloads & Multipart Uploads

### Binary Download Helpers

- `$client->invoices->downloadPdf($id)` → `BinaryFile`
- `$client->invoices->downloadXml($id)` → `BinaryFile`
- `$client->invoices->getDownloadUrls($id)` → 5-minute signed URLs
- `$client->retentions->downloadPdf($id)` / `downloadXml($id)` → `BinaryFile`
- `$client->payroll->downloadXml($id)` → `BinaryFile` (handles both raw `application/xml` and base64 JSON)
- `$client->satBulkDownload->downloadPackageZip($packageId)` → `BinaryFile`
- `$client->satBulkDownload->downloadSatPdf($uuid)` → `BinaryFile`

### Multipart Uploads

Use `Gigstack\Files\FileUpload` (`new FileUpload(...)` or `FileUpload::fromPath(...)`) with any of the 8 multipart upload endpoints (`branding->uploadLogo`, `clients->uploadSupportDocument`, `clients->uploadCsf`, `invoices->uploadSupportDocument`, `payments->uploadSupportDocument`, `platformPayouts->createRun`, `satBulkDownload->uploadFiel`, `teams->connectSat`):

```php
use Gigstack\Files\FileUpload;

$client->teams->connectSat('team_123', [
    'cert' => FileUpload::fromPath('/secure/csd.cer'),
    'key' => FileUpload::fromPath('/secure/csd.key'),
    'keyPass' => getenv('CSD_PASSWORD') ?: '',
]);
```

## Raw Requests

When you need the full unparsed HTTP response (headers, status code, or top-level sibling fields such as `operation`), use `rawRequest()`:

```php
$response = $client->rawRequest('POST', '/webhooks', [], [
    'url' => 'https://example.com/webhooks/gigstack',
    'events' => ['invoice.created'],
    'version' => 'v2',
], null, 'bearer', 'application/json');
```

## Resource Reference (30 Resources, 378 Operations)

| Client Property | Class | Operations |
| --- | --- | ---: |
| `$client->accountApprovals` | `AccountApprovalsResource` | 7 |
| `$client->apiKeys` | `APIKeysResource` | 12 |
| `$client->auth` | `AuthResource` | 4 |
| `$client->billing` | `BillingResource` | 16 |
| `$client->branding` | `BrandingResource` | 7 |
| `$client->clients` | `ClientsResource` | 14 |
| `$client->documents` | `DocumentsResource` | 8 |
| `$client->emailDomain` | `EmailDomainResource` | 7 |
| `$client->fiscalHandoff` | `FiscalHandoffResource` | 5 |
| `$client->googleSheets` | `GoogleSheetsResource` | 12 |
| `$client->integrations` | `IntegrationsResource` | 38 |
| `$client->invoices` | `InvoicesResource` | 35 |
| `$client->journeyGroups` | `JourneyGroupsResource` | 8 |
| `$client->journeys` | `JourneysResource` | 11 |
| `$client->oauth2` | `OAuth2Resource` | 7 |
| `$client->payments` | `PaymentsResource` | 30 |
| `$client->payroll` | `PayrollResource` | 5 |
| `$client->platformPayouts` | `PlatformPayoutsResource` | 5 |
| `$client->pricing` | `PricingResource` | 1 |
| `$client->providerSetup` | `ProviderSetupResource` | 4 |
| `$client->receipts` | `ReceiptsResource` | 10 |
| `$client->retentions` | `RetentionsResource` | 6 |
| `$client->satBulkDownload` | `SatBulkDownloadResource` | 30 |
| `$client->satCatalogs` | `SatCatalogsResource` | 3 |
| `$client->satLists` | `SatListsResource` | 3 |
| `$client->services` | `ServicesResource` | 6 |
| `$client->teams` | `TeamsResource` | 44 |
| `$client->users` | `UsersResource` | 14 |
| `$client->webhooks` | `WebhooksResource` | 13 |
| `$client->yourAccount` | `YourAccountResource` | 13 |

## Development & Verification

```bash
composer validate --strict
composer install
vendor/bin/phpunit
vendor/bin/phpstan analyse
```

## License

MIT — Copyright (c) 2026 gigstack
