## Summary

<!-- Describe what changed and why. Link any related issues or backend API v2 PRs. -->

## Affected Areas

- [ ] `spec/` / `scripts/`
- [ ] `sdks/typescript/` (`@gigstack/sdk`)
- [ ] `sdks/python/` (`gigstack`)
- [ ] `sdks/go/` (`github.com/disruptive-learning/gigstack-sdk/sdks/go`)
- [ ] `sdks/php/` (`gigstack/gigstack-php`)
- [ ] `sdks/csharp/` (`Gigstack`)
- [ ] `sdks/java/` (`pro.gigstack:gigstack-java`)
- [ ] `.github/` / `docs/`

## Checklist

### Parity & Spec
- [ ] `node scripts/parity-check.mjs` passes (`378/378` operations across affected SDKs)
- [ ] `node scripts/sync-spec.mjs --check` passes (when `spec/` is updated)

### Tests & Security
- [ ] Unit tests cover the change or regression (using injected/mocked clocks — no real `sleep` calls)
- [ ] `./scripts/verify-all.sh` passes locally for all affected SDKs
- [ ] Runtime dependency budgets preserved (`typescript`: 0, `python`: `httpx` only, `go`: 0, `php`: 0, `csharp`: 0 on .NET 8+, `java`: `gson` only)
- [ ] Security invariants preserved (HTTPS-only outside localhost, redirects disabled, path-param traversal guard, no API key leakage)

### Brand Hygiene & Docs
- [ ] Lowercase `gigstack` used in all prose, READMEs, package descriptions, error messages, and `User-Agent` headers (never `GigStack`, never `github.com/GigStack`)
- [ ] No secrets, tokens, or live API keys committed
- [ ] `CHANGELOG.md` and SDK README/examples updated where applicable
