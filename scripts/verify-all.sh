#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

# Prefer keg-only Homebrew PHP 8.4 when installed on macOS for stable PHPUnit/PHPStan compatibility
if [ -d "/opt/homebrew/opt/php@8.4/bin" ]; then
  export PATH="/opt/homebrew/opt/php@8.4/bin:$PATH"
fi

echo "==> [1/7] Spec integrity, webhook vectors & brand hygiene"
node scripts/parity-check.mjs --spec-only

if [ -d "sdks/typescript" ]; then
  echo "==> [2/7] TypeScript SDK (@gigstack/sdk)"
  (
    cd sdks/typescript
    npm run typecheck
    npm run build
    npm test
    npm pack --dry-run >/dev/null
  )
else
  echo "==> [2/7] TypeScript SDK not present yet (skipped)"
fi

if [ -d "sdks/python" ]; then
  echo "==> [3/7] Python SDK (gigstack)"
  (
    cd sdks/python
    uv run ruff check src tests
    uv run mypy src
    uv run pytest
    uv build
  )
else
  echo "==> [3/7] Python SDK not present yet (skipped)"
fi

if [ -d "sdks/go" ]; then
  echo "==> [4/7] Go SDK (github.com/disruptive-learning/gigstack-sdk/sdks/go)"
  (
    cd sdks/go
    go vet ./...
    go test -race ./...
    go build ./...
  )
else
  echo "==> [4/7] Go SDK not present yet (skipped)"
fi

if [ -d "sdks/php" ]; then
  echo "==> [5/7] PHP SDK (gigstack/gigstack-php)"
  (
    cd sdks/php
    composer validate --strict
    vendor/bin/phpunit
    vendor/bin/phpstan analyse
  )
else
  echo "==> [5/7] PHP SDK not present yet (skipped)"
fi

if [ -d "sdks/csharp" ]; then
  echo "==> [6/7] C# SDK (Gigstack)"
  (
    python3 scripts/generate-csharp-java.py --check csharp
    cd sdks/csharp
    dotnet test tests
    dotnet build examples
    dotnet pack src/Gigstack
  )
else
  echo "==> [6/7] C# SDK not present yet (skipped)"
fi

if [ -d "sdks/java" ]; then
  echo "==> [7/7] Java SDK (pro.gigstack:gigstack-java)"
  (
    python3 scripts/generate-csharp-java.py --check java
    cd sdks/java
    mvn -B verify
  )
else
  echo "==> [7/7] Java SDK not present yet (skipped)"
fi

echo "==> All checks passed!"
