# Releasing gigstack-sdk

This runbook covers the one-time registry setup and day-to-day release process for all official gigstack API v2 SDKs in `disruptive-learning/gigstack-sdk`.

> **Brand & Repository Rules**
> - Always write lowercase **`gigstack`** in prose, release notes, package descriptions, READMEs, and `User-Agent` headers (language-idiomatic PascalCase class names such as `Gigstack`, `GigstackClient`, and `GigstackError` are fine inside code).
> - Never use `GigStack` anywhere in this repository.
> - Always point links, package metadata, and Go module paths to **`https://github.com/disruptive-learning/gigstack-sdk`** — never `github.com/GigStack` (that GitHub organization is unrelated to gigstack).

---

## Release Matrix

Each SDK is versioned and released independently via its own Git tag prefix and GitHub Actions workflow:

| SDK | Package / Module | Git Tag | Release Workflow | Target Registry | Publishing Auth |
|---|---|---|---|---|---|
| **TypeScript** | `@gigstack/sdk` | `typescript/vX.Y.Z` | `.github/workflows/release-typescript.yml` | npm (`registry.npmjs.org`) + GH Release (+ optional GH Packages mirror) | npm OIDC Trusted Publishing (`id-token: write`, `--provenance`) or `NPM_TOKEN` fallback |
| **Python** | `gigstack` | `python/vX.Y.Z` | `.github/workflows/release-python.yml` | PyPI (`pypi.org`) + GH Release | PyPI OIDC Trusted Publishing (`id-token: write`) or `PYPI_API_TOKEN` fallback |
| **Go** | `github.com/disruptive-learning/gigstack-sdk/sdks/go` | `sdks/go/vX.Y.Z` | `.github/workflows/release-go.yml` | `proxy.golang.org` / `pkg.go.dev` + GH Release | Native public Git tag (zero external secrets) |
| **PHP** | `gigstack/gigstack-php` | `php/vX.Y.Z` | `.github/workflows/release-php.yml` | Packagist (`packagist.org`) via `disruptive-learning/gigstack-php` + GH Release | `PHP_SPLIT_DEPLOY_KEY` (SSH deploy key) or `PHP_SPLIT_TOKEN` |
| **C#** | `Gigstack` | `csharp/vX.Y.Z` | `.github/workflows/release-csharp.yml` | NuGet (`nuget.org`) + GH Release | NuGet OIDC Trusted Publishing (`id-token: write`) |
| **Java** | `pro.gigstack:gigstack-java` | `java/vX.Y.Z` | `.github/workflows/release-java.yml` | `maven` branch of this repository + GH Release | `GITHUB_TOKEN` (zero external secrets) |

---

## Part 1: One-Time Repository & Registry Setup (Repo Admin)

Complete these steps **once** before cutting `v0.1.0` releases.

### 1. Make `disruptive-learning/gigstack-sdk` Public

Public visibility is required for Go module downloads (`proxy.golang.org` / `pkg.go.dev`), Packagist indexing, npm Sigstore provenance (`--provenance`), and OIDC Trusted Publishing.

```bash
# Confirm no secrets or private files exist before flipping visibility
node scripts/parity-check.mjs --spec-only

# Flip repository visibility to public (requires admin permissions on disruptive-learning/gigstack-sdk)
gh repo edit disruptive-learning/gigstack-sdk --visibility public --accept-visibility-change-consequences
```

### 2. npm (`@gigstack/sdk`) — Claim Scope & Configure OIDC Trusted Publisher

> **Why `@gigstack/sdk`?** Unscoped `gigstack` on npm is permanently occupied by the official CLI (`disruptive-learning/gigstack-cli`).

1. **Claim the free `@gigstack` npm organization:**
   - Sign in to [npmjs.com](https://www.npmjs.com/) and visit <https://www.npmjs.com/org/create>.
   - Create a free public organization named `gigstack` (or add the gigstack maintainers).
2. **Configure npm OIDC Trusted Publishing (recommended — zero long-lived secrets):**
   - For the very first publish of a brand-new package on npm, either create a Trusted Publisher directly on the `@gigstack/sdk` package settings page (after initial publish or via npm org settings) with:
     - **Publisher:** `GitHub Actions`
     - **Organization or user:** `disruptive-learning`
     - **Repository:** `gigstack-sdk`
     - **Workflow filename:** `release-typescript.yml`
     - **Environment:** *(leave blank)*
3. **Optional fallback (`NPM_TOKEN`, useful for first-publish bootstrap if needed):**
   - Create a granular Access Token on npmjs.com with **Read and write** permission scoped to `@gigstack/sdk` (enable "Bypass 2FA for automation").
   - Store it in GitHub Actions secrets:
     ```bash
     gh secret set NPM_TOKEN --repo disruptive-learning/gigstack-sdk
     ```
   - Once OIDC Trusted Publishing is configured on `@gigstack/sdk`, delete `NPM_TOKEN` (`gh secret delete NPM_TOKEN --repo disruptive-learning/gigstack-sdk`) so every subsequent release uses short-lived OIDC tokens exclusively.

### 3. PyPI (`gigstack`) — Configure Pending Publisher (OIDC)

PyPI supports **Pending Publishers**, so zero API tokens are needed even for the very first `0.1.0` publish:

1. Sign in to [pypi.org](https://pypi.org/) and open <https://pypi.org/manage/account/publishing/>.
2. Under **Add a new pending publisher**, enter:
   - **PyPI Project Name:** `gigstack`
   - **Owner:** `disruptive-learning`
   - **Repository name:** `gigstack-sdk`
   - **Workflow name:** `release-python.yml`
   - **Environment name:** *(leave blank)*
3. Click **Add**.
4. *(Optional fallback only)* If you ever need to publish with an API token instead of OIDC, set `PYPI_API_TOKEN`:
   ```bash
   gh secret set PYPI_API_TOKEN --repo disruptive-learning/gigstack-sdk
   ```

### 4. Go (`github.com/disruptive-learning/gigstack-sdk/sdks/go`)

No external accounts, tokens, or registry configuration are required. Once `disruptive-learning/gigstack-sdk` is public (Step 1) and a `sdks/go/vX.Y.Z` tag is pushed, `.github/workflows/release-go.yml` automatically warms `proxy.golang.org`.

### 5. Packagist (`gigstack/gigstack-php`) — Split Repo & Webhook

Packagist requires `composer.json` at the root of a Git repository, so `release-php.yml` splits `sdks/php/` into a dedicated public read-only mirror repository `disruptive-learning/gigstack-php`.

1. **Create the public read-only split repository:**
   ```bash
   gh repo create disruptive-learning/gigstack-php --public \
     --description "Read-only split of the official gigstack PHP SDK (contribute at github.com/disruptive-learning/gigstack-sdk)"
   ```
2. **Create a dedicated SSH deploy key and wire it between the two repos:**
   ```bash
   TMP_KEY_DIR="$(mktemp -d)"
   ssh-keygen -t ed25519 -N "" -C "gigstack-sdk-php-split" -f "${TMP_KEY_DIR}/php_split_key"

   # Add public key with write access to the split repo
   gh repo deploy-key add "${TMP_KEY_DIR}/php_split_key.pub" \
     --repo disruptive-learning/gigstack-php \
     --title "gigstack-sdk release-php.yml split key" \
     --allow-write

   # Store private key as a secret in the monorepo
   gh secret set PHP_SPLIT_DEPLOY_KEY \
     --repo disruptive-learning/gigstack-sdk < "${TMP_KEY_DIR}/php_split_key"

   # Clean up temporary key material immediately
   rm -rf "${TMP_KEY_DIR}"
   ```
   *(Alternative: instead of an SSH deploy key, you may store a fine-grained PAT with `Contents: Read and write` on `disruptive-learning/gigstack-php` as `PHP_SPLIT_TOKEN`.)*
3. **Register on Packagist (after the first `php/v0.1.0` split pushes `composer.json` to `gigstack-php`):**
   - Sign in to [packagist.org](https://packagist.org/) and open <https://packagist.org/packages/submit>.
   - Submit `https://github.com/disruptive-learning/gigstack-php`.
   - Connect the **Packagist GitHub App** on `disruptive-learning/gigstack-php` so future tags sync to Packagist automatically.

### 6. NuGet (`Gigstack`)

1. Sign in to [nuget.org](https://www.nuget.org/) with a Microsoft account (it needs two-factor authentication) and choose a username.
2. **Publish the first version** in one of these ways:
   - Upload `Gigstack.X.Y.Z.nupkg` by hand at <https://www.nuget.org/packages/manage/upload>. It needs no API key.
   - Do step 3 and push the tag `csharp/vX.Y.Z`.
3. **Configure Trusted Publishing** (your username → **Trusted Publishing** → add a policy):
   - **Repository Owner:** `disruptive-learning`
   - **Repository:** `gigstack-sdk`
   - **Workflow File:** `release-csharp.yml`
   - **Environment:** *(leave blank)*
4. Store the username of the policy's owner (not the email):
   ```bash
   gh secret set NUGET_USER --repo disruptive-learning/gigstack-sdk
   ```

### 7. Java (`pro.gigstack:gigstack-java`)

No external accounts, tokens, or registry configuration are required. `release-java.yml` creates the `maven` branch on the first release and adds each version to it. Never edit that branch by hand, and never delete it: customers download the package from it.

> **Maven Central:** since October 1, 2026, [Maven Central requires a paid Publisher Pro subscription](https://central.sonatype.org/publish/maven-central-publishing-limits/) for SDKs of commercial services, whatever their volume. If gigstack subscribes, the coordinates stay the same and customers only remove the `<repository>`. `pom.xml` already has the metadata, the sources and the Javadoc that Maven Central asks for; what is left is to verify the `pro.gigstack` namespace through the DNS of `gigstack.pro`, sign the files with GPG, and add the `central-publishing-maven-plugin`.

---

## Part 2: Pre-Release Verification

Before tagging any release:

1. **Bump versions in the target SDK** on a feature branch off `main` and update `CHANGELOG.md`:
   - **TypeScript:** `sdks/typescript/package.json` (`"version": "X.Y.Z"`, plus `sdks/typescript/package-lock.json`) **and** `sdks/typescript/src/version.ts` (`export const SDK_VERSION = "X.Y.Z";`).
   - **Python:** `sdks/python/pyproject.toml` (`version = "X.Y.Z"`) **and** `sdks/python/src/gigstack/_version.py` (`__version__ = "X.Y.Z"`).
   - **Go:** `Version` constant in `sdks/go/` (`const Version = "X.Y.Z"`).
   - **PHP:** `VERSION` constant in `sdks/php/src/` (`const VERSION = 'X.Y.Z';`).
   - **C#:** `<Version>` in `sdks/csharp/src/Gigstack/Gigstack.csproj`.
   - **Java:** `<version>` in `sdks/java/pom.xml`, `VERSION` in `sdks/java/src/main/java/pro/gigstack/Core.java`, and the installation examples in `sdks/java/README.md`.
2. **Run full local verification:**
   ```bash
   node scripts/parity-check.mjs
   ./scripts/verify-all.sh
   ```
3. **Open a PR against `main`**, wait for the `CI` workflow to pass completely across all matrices, and merge into `main`.
4. **Optional dry-run via GitHub Actions** before pushing a real tag:
   ```bash
   gh workflow run release-typescript.yml --repo disruptive-learning/gigstack-sdk -f dry_run=true
   gh workflow run release-python.yml     --repo disruptive-learning/gigstack-sdk -f dry_run=true
   gh workflow run release-go.yml         --repo disruptive-learning/gigstack-sdk -f dry_run=true
   gh workflow run release-php.yml        --repo disruptive-learning/gigstack-sdk -f dry_run=true
   gh workflow run release-csharp.yml     --repo disruptive-learning/gigstack-sdk -f dry_run=true
   gh workflow run release-java.yml       --repo disruptive-learning/gigstack-sdk -f dry_run=true
   ```

---

## Part 3: Cutting a Release

Always tag from an up-to-date, clean checkout of `main`:

```bash
git checkout main
git pull --ff-only origin main
```

### TypeScript (`@gigstack/sdk`)

```bash
git tag -a typescript/v0.1.0 -m "Release @gigstack/sdk v0.1.0"
git push origin typescript/v0.1.0
```

Watch the workflow:
```bash
gh run list --repo disruptive-learning/gigstack-sdk --workflow=release-typescript.yml --limit 3
```

*(Optional)* Also mirror `@disruptive-learning/gigstack-sdk` to GitHub Packages:
```bash
gh workflow run release-typescript.yml --repo disruptive-learning/gigstack-sdk \
  -f tag=typescript/v0.1.0 -f dry_run=false -f publish_github_packages=true
```

### Python (`gigstack`)

```bash
git tag -a python/v0.1.0 -m "Release gigstack (Python) v0.1.0"
git push origin python/v0.1.0
```

Watch the workflow:
```bash
gh run list --repo disruptive-learning/gigstack-sdk --workflow=release-python.yml --limit 3
```

### Go (`github.com/disruptive-learning/gigstack-sdk/sdks/go`)

```bash
git tag -a sdks/go/v0.1.0 -m "Release gigstack Go SDK v0.1.0"
git push origin sdks/go/v0.1.0
```

Watch the workflow:
```bash
gh run list --repo disruptive-learning/gigstack-sdk --workflow=release-go.yml --limit 3
```

### PHP (`gigstack/gigstack-php`)

```bash
git tag -a php/v0.1.0 -m "Release gigstack/gigstack-php v0.1.0"
git push origin php/v0.1.0
```

Watch the workflow:
```bash
gh run list --repo disruptive-learning/gigstack-sdk --workflow=release-php.yml --limit 3
```

### C# (`Gigstack`)

```bash
git tag -a csharp/v0.1.0 -m "Release Gigstack (C#) v0.1.0"
git push origin csharp/v0.1.0
```

Watch the workflow:
```bash
gh run list --repo disruptive-learning/gigstack-sdk --workflow=release-csharp.yml --limit 3
```

### Java (`pro.gigstack:gigstack-java`)

```bash
git tag -a java/v0.1.0 -m "Release gigstack-java v0.1.0"
git push origin java/v0.1.0
```

Watch the workflow:
```bash
gh run list --repo disruptive-learning/gigstack-sdk --workflow=release-java.yml --limit 3
```

---

## Part 4: Post-Release Live Registry Verification

Verify each published package from a clean temporary directory outside the monorepo:

### TypeScript (`@gigstack/sdk`)
```bash
TMP="$(mktemp -d)" && (
  cd "$TMP"
  npm init -y >/dev/null
  npm install @gigstack/sdk@0.1.0
  node --input-type=module -e "import { Gigstack } from '@gigstack/sdk'; console.log(typeof new Gigstack({ apiKey: 'sk_test_verify' }).invoices.createIncome);"
) && rm -rf "$TMP"
```

### Python (`gigstack`)
```bash
TMP="$(mktemp -d)" && (
  cd "$TMP"
  uv venv .venv
  uv pip install --python .venv/bin/python gigstack==0.1.0
  .venv/bin/python -c "import gigstack; print(gigstack.__version__, gigstack.Gigstack)"
) && rm -rf "$TMP"
```

### Go (`github.com/disruptive-learning/gigstack-sdk/sdks/go`)
```bash
TMP="$(mktemp -d)" && (
  cd "$TMP"
  go mod init example.com/verify-gigstack
  go get github.com/disruptive-learning/gigstack-sdk/sdks/go@v0.1.0
  curl -sS https://proxy.golang.org/github.com/disruptive-learning/gigstack-sdk/sdks/go/@v/v0.1.0.info
  echo ""
) && rm -rf "$TMP"
```

### PHP (`gigstack/gigstack-php`)
```bash
TMP="$(mktemp -d)" && (
  cd "$TMP"
  composer require gigstack/gigstack-php:0.1.0
  php -r "require 'vendor/autoload.php'; echo (new Gigstack\GigstackClient(apiKey: 'sk_test_verify'))::class . PHP_EOL;"
) && rm -rf "$TMP"
```

### C# (`Gigstack`)
```bash
TMP="$(mktemp -d)" && (
  cd "$TMP"
  dotnet new console
  dotnet add package Gigstack --version 0.1.0
  echo 'System.Console.WriteLine(new Gigstack.GigstackClient("sk_test_verify").Invoices);' > Program.cs
  dotnet run
) && rm -rf "$TMP"
```

### Java (`pro.gigstack:gigstack-java`)
```bash
mvn dependency:get -Dartifact=pro.gigstack:gigstack-java:0.1.0 \
  -DremoteRepositories=https://raw.githubusercontent.com/disruptive-learning/gigstack-sdk/maven
```

---

## Part 5: Prereleases, Hotfixes & Recovery

### Prereleases
- Use standard semver prerelease tags:
  - TypeScript: `typescript/v0.2.0-rc.1` (automatically published under the npm `next` dist-tag and marked as a GitHub prerelease).
  - Python: `python/v0.2.0rc1` (PEP 440 prerelease; marked as a GitHub prerelease).
  - Go: `sdks/go/v0.2.0-rc.1` (marked as a GitHub prerelease).
  - PHP: `php/v0.2.0-rc.1` (marked as a GitHub prerelease).
  - C#: `csharp/v0.2.0-rc.1` (NuGet hides it unless you ask for prereleases; marked as a GitHub prerelease).
  - Java: `java/v0.2.0-rc.1` (marked as a GitHub prerelease).

### Hotfixes
- Never move, force-push, or re-publish an already-published version tag. Registries (PyPI, `proxy.golang.org`, npm, NuGet) treat published versions as immutable.
- Always cut a patch bump (`vX.Y.(Z+1)`):
  1. Branch off `main` (`git checkout -b fix/<issue>`).
  2. Apply the fix, add a regression test, bump the SDK version to `X.Y.(Z+1)`, and update `CHANGELOG.md`.
  3. Open a PR to `main`, wait for green `CI`, and merge.
  4. Tag and push `<sdk>/vX.Y.(Z+1)` from `main`.

### Recovery from a Bad Release
- **npm:** Prefer deprecating over unpublishing: `npm deprecate @gigstack/sdk@X.Y.Z "Superseded by X.Y.(Z+1)"`, then immediately release `X.Y.(Z+1)`.
- **PyPI:** Yank the broken release from `https://pypi.org/manage/project/gigstack/releases/` and immediately publish `X.Y.(Z+1)`.
- **Go:** Add a `retract vX.Y.Z // reason` directive in `sdks/go/go.mod` and tag `sdks/go/vX.Y.(Z+1)`.
- **PHP / Packagist:** Publish `php/vX.Y.(Z+1)` immediately so Composer resolves to the fixed patch release.
- **NuGet:** Versions cannot be deleted. Unlist the broken one at `https://www.nuget.org/packages/Gigstack` (**Manage package** → **Listing**) and publish `csharp/vX.Y.(Z+1)` immediately.
- **Java:** Publish `java/vX.Y.(Z+1)` immediately. Leave the broken version in the `maven` branch, so the builds that use it keep working.
