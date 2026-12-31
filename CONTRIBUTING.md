# Contributing to gigstack-sdk

Thank you for helping improve the official gigstack API v2 SDKs!

## Repository Layout

- `spec/` — Canonical API v2 endpoint manifest (`api-v2-endpoints.json`), OpenAPI 3.0.3 snapshot (`openapi.json`), SDK operation map (`sdk-operations.json`), and shared cross-language test vectors (`test-vectors.json`).
- `scripts/` — Parity checker (`parity-check.mjs`), C# and Java code generator (`generate-csharp-java.py`), backend spec sync validator (`sync-spec.mjs`), and local all-in-one verification script (`verify-all.sh`).
- `sdks/typescript/` — TypeScript / JavaScript SDK (`@gigstack/sdk`).
- `sdks/python/` — Python SDK (`gigstack`).
- `sdks/go/` — Go SDK (`github.com/disruptive-learning/gigstack-sdk/sdks/go`).
- `sdks/php/` — PHP SDK (`gigstack/gigstack-php`).
- `sdks/csharp/` — C# / .NET SDK (`Gigstack`).
- `sdks/java/` — Java SDK (`pro.gigstack:gigstack-java`).

## Brand & Naming Rules

- Always write **lowercase `gigstack`** in prose, READMEs, package descriptions, error messages, and `User-Agent` headers.
- Language-idiomatic PascalCase class/type names (`Gigstack`, `GigstackClient`, `GigstackError`, PHP namespace `Gigstack\`) are expected in code, but never use `GigStack`.
- Always link to `https://github.com/disruptive-learning/gigstack-sdk` (never `github.com/GigStack`).

## Adding or Updating API v2 Endpoints

1. Sync `spec/openapi.json` from the backend OpenAPI spec:
   ```bash
   node scripts/sync-spec.mjs --check
   ```
2. Update `spec/api-v2-endpoints.json` and `spec/sdk-operations.json` with the new operation metadata and collision-free method names.
3. Implement the operation across all six SDKs (`typescript`, `python`, `go`, `php`, `csharp`, `java`). For C# and Java, the code generator does it:
   ```bash
   python3 scripts/generate-csharp-java.py
   ```
4. Verify 100% parity and run all test suites:
   ```bash
   node scripts/parity-check.mjs
   ./scripts/verify-all.sh
   ```

## Branch & Pull Request Workflow

- `gigstack-sdk` uses a single default branch (`main`).
- Always branch off `main` and open a pull request targeting `main` — never push directly to `main`.
- Every PR must pass `parity-check.mjs` and the full CI matrix across TypeScript, Python, Go, PHP, C#, and Java.
