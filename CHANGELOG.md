# Changelog

All notable changes to the gigstack SDK monorepo are documented in this file.
Individual SDKs follow semantic versioning and are tagged independently (`typescript/vX.Y.Z`, `python/vX.Y.Z`, `sdks/go/vX.Y.Z`, `php/vX.Y.Z`, `csharp/vX.Y.Z`, `java/vX.Y.Z`).

## [Unreleased]

### Added
- Canonical gigstack API v2 specification (`spec/api-v2-endpoints.json`, `spec/openapi.json`, `spec/sdk-operations.json`, `spec/test-vectors.json`) covering all **378 endpoints across 30 resource groups**.
- Automated cross-SDK parity verification (`scripts/parity-check.mjs`, `scripts/sync-spec.mjs`, `scripts/verify-all.sh`).
- Official TypeScript / JavaScript SDK (`@gigstack/sdk`) — zero runtime dependencies, dual ESM/CJS, 378/378 endpoints.
- Official Python SDK (`gigstack`) — sync & async (`httpx`), PEP 561 typed, 378/378 endpoints.
- Official Go SDK (`github.com/disruptive-learning/gigstack-sdk/sdks/go`) — zero external dependencies, `context.Context`, 378/378 endpoints.
- Official PHP SDK (`gigstack/gigstack-php`) — PHP 8.1+, zero Composer runtime dependencies, 378/378 endpoints.
- Official C# / .NET SDK (`Gigstack`) — .NET 8+ and .NET Framework 4.8, typed inputs, 378/378 endpoints.
- Official Java SDK (`pro.gigstack:gigstack-java`) — Java 11+, Gson as its only dependency, typed inputs, 378/378 endpoints.
- Code generator for the C# and Java operations and inputs (`scripts/generate-csharp-java.py`).
- GitHub Actions CI matrix and OIDC Trusted Publishing / monorepo split release workflows.
