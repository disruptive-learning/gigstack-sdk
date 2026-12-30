# Canonical gigstack API v2 Specification (`spec/`)

This directory holds the single source of truth shared across all official gigstack SDKs (TypeScript, Python, Go, PHP).

## Files

- `api-v2-endpoints.json` — Canonical machine-readable manifest of all **378** public gigstack API v2 endpoints across **30** resource groups (`371` public OpenAPI 3.0.3 endpoints + `7` public OAuth 2.0 PKCE endpoints; `0` staging-only endpoints).
- `openapi.json` — Vendored OpenAPI 3.0.3 snapshot copied from `backend/docs/api/openapi.json` (371 API v2 operations).
- `sdk-operations.json` — Deterministic cross-SDK method map linking all 378 `operationId`s to idiomatic camelCase, snake_case, and PascalCase resource/method names, path/query/body params, unwrap modes, pagination styles, auth modes, and idempotency contracts. Every SDK's dynamic parity test loads this file directly and executes all 378 real client methods against an in-process mock HTTP transport.
- `sdk-manifest.schema.json` — JSON Schema for `sdk-operations.json`.
- `test-vectors.json` — Shared cross-language test vectors for webhook HMAC-SHA256 verification (both Scheme A Svix-style using the full `whsec_...` UTF-8 secret and Scheme B legacy `X-Gigstack-Signature`), all 5 API v2 error wire shapes + HTTP 200 `{ "success": false }`, and SSRF/path-traversal rejection cases.

## Checking for Backend Spec Drift

From the gigstack workspace (when `../backend/docs/api/openapi.json` is present):

```bash
node scripts/sync-spec.mjs --check
```

To copy an updated OpenAPI snapshot from `../backend/docs/api/openapi.json`:

```bash
node scripts/sync-spec.mjs --write
```

After updating the spec, run:

```bash
node scripts/parity-check.mjs
```
