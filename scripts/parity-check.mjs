#!/usr/bin/env node
/**
 * Cross-SDK parity, spec integrity, webhook test-vector, and brand/security hygiene gate
 * for gigstack-sdk (zero runtime dependencies, Node 20+).
 *
 * Usage:
 *   node scripts/parity-check.mjs                 # Spec + hygiene + all present SDK parity suites
 *   node scripts/parity-check.mjs --spec-only     # Spec + crypto vectors + hygiene only
 *   node scripts/parity-check.mjs --sdk=typescript
 *   node scripts/parity-check.mjs --sdk=python
 *   node scripts/parity-check.mjs --sdk=go
 *   node scripts/parity-check.mjs --sdk=php
 *   node scripts/parity-check.mjs --sdk=csharp
 *   node scripts/parity-check.mjs --sdk=java
 */

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");

const args = process.argv.slice(2);
const specOnly = args.includes("--spec-only");
const sdkFilterArg = args.find((a) => a.startsWith("--sdk="));
const sdkFilter = sdkFilterArg ? sdkFilterArg.slice("--sdk=".length) : null;

const RESERVED_IDENTIFIERS = new Set([
  "False", "None", "True", "and", "as", "assert", "async", "await", "break",
  "class", "continue", "def", "del", "elif", "else", "except", "finally", "for",
  "from", "global", "if", "import", "in", "is", "lambda", "nonlocal", "not",
  "or", "pass", "raise", "return", "try", "while", "with", "yield",
  "default", "function", "new", "switch", "case", "typeof", "void", "export",
  "func", "go", "chan", "defer", "interface", "map", "package", "range", "select", "struct", "type", "var",
]);

const errors = [];
const notes = [];

function fail(msg) {
  errors.push(msg);
}

function readJson(relPath) {
  const full = path.join(ROOT, relPath);
  if (!fs.existsSync(full)) {
    fail(`Missing required file: ${relPath}`);
    return null;
  }
  try {
    return JSON.parse(fs.readFileSync(full, "utf8"));
  } catch (err) {
    fail(`Invalid JSON in ${relPath}: ${err.message}`);
    return null;
  }
}

function verifySpecIntegrity() {
  const endpointsDoc = readJson("spec/api-v2-endpoints.json");
  const opsDoc = readJson("spec/sdk-operations.json");
  const openapiDoc = readJson("spec/openapi.json");
  const schemaDoc = readJson("spec/sdk-manifest.schema.json");
  if (!endpointsDoc || !opsDoc || !openapiDoc || !schemaDoc) return;

  const endpoints = endpointsDoc.endpoints ?? [];
  const operations = opsDoc.operations ?? [];

  if (endpoints.length !== operations.length) {
    fail(`Operation count mismatch: api-v2-endpoints.json has ${endpoints.length}, sdk-operations.json has ${operations.length}`);
  }

  const epByOpId = new Map();
  for (const ep of endpoints) {
    if (epByOpId.has(ep.operationId)) {
      fail(`Duplicate operationId in api-v2-endpoints.json: ${ep.operationId}`);
    }
    epByOpId.set(ep.operationId, ep);
  }

  const seenOpIds = new Set();
  const seenRouteKeys = new Set();
  const seenCamel = new Set();
  const seenSnake = new Set();
  const seenPascal = new Set();

  for (const op of operations) {
    if (seenOpIds.has(op.operationId)) {
      fail(`Duplicate operationId in sdk-operations.json: ${op.operationId}`);
    }
    seenOpIds.add(op.operationId);

    const ep = epByOpId.get(op.operationId);
    if (!ep) {
      fail(`Unknown operationId in sdk-operations.json: ${op.operationId}`);
      continue;
    }

    if (op.http_method !== ep.method) {
      fail(`HTTP method mismatch for ${op.operationId}: ${op.http_method} !== ${ep.method}`);
    }
    if (op.relative_path !== ep.relative_path) {
      fail(`relative_path mismatch for ${op.operationId}: ${op.relative_path} !== ${ep.relative_path}`);
    }
    if (op.resource !== ep.resource) {
      fail(`resource mismatch for ${op.operationId}: ${op.resource} !== ${ep.resource}`);
    }

    const routeKey = `${op.http_method} ${op.relative_path}`;
    if (seenRouteKeys.has(routeKey)) {
      fail(`Duplicate route in sdk-operations.json: ${routeKey}`);
    }
    seenRouteKeys.add(routeKey);

    // Check path_params match placeholders in relative_path
    const placeholders = [...op.relative_path.matchAll(/\{([^}]+)\}/g)].map((m) => m[1]);
    if (JSON.stringify(placeholders) !== JSON.stringify(op.path_params)) {
      fail(`path_params mismatch for ${op.operationId}: placeholders=${JSON.stringify(placeholders)} vs path_params=${JSON.stringify(op.path_params)}`);
    }

    // Check GET never has has_body
    if (op.http_method === "GET" && op.has_body) {
      fail(`GET operation ${op.operationId} must not set has_body=true`);
    }

    // Check identifier formats, reserved keywords, and per-resource uniqueness
    if (!/^[a-z][A-Za-z0-9]*$/.test(op.method_camel)) {
      fail(`Invalid method_camel for ${op.operationId}: ${op.method_camel}`);
    }
    if (!/^[a-z][a-z0-9_]*$/.test(op.method_snake)) {
      fail(`Invalid method_snake for ${op.operationId}: ${op.method_snake}`);
    }
    if (!/^[A-Z][A-Za-z0-9]*$/.test(op.method_pascal)) {
      fail(`Invalid method_pascal for ${op.operationId}: ${op.method_pascal}`);
    }

    if (RESERVED_IDENTIFIERS.has(op.method_camel) || RESERVED_IDENTIFIERS.has(op.method_snake)) {
      fail(`Reserved keyword used in method name for ${op.operationId}: ${op.method_camel} / ${op.method_snake}`);
    }

    const kCamel = `${op.resource_camel}.${op.method_camel}`;
    const kSnake = `${op.resource_snake}.${op.method_snake}`;
    const kPascal = `${op.resource_pascal}.${op.method_pascal}`;
    if (seenCamel.has(kCamel)) fail(`Duplicate camelCase method: ${kCamel}`);
    if (seenSnake.has(kSnake)) fail(`Duplicate snake_case method: ${kSnake}`);
    if (seenPascal.has(kPascal)) fail(`Duplicate PascalCase method: ${kPascal}`);
    seenCamel.add(kCamel);
    seenSnake.add(kSnake);
    seenPascal.add(kPascal);
  }

  for (const ep of endpoints) {
    if (!seenOpIds.has(ep.operationId)) {
      fail(`Missing operationId in sdk-operations.json: ${ep.operationId}`);
    }
  }

  // Verify every OpenAPI 3.0.3 operation in spec/openapi.json is present in sdk-operations.json
  let openapiOpCount = 0;
  for (const [p, methodsObj] of Object.entries(openapiDoc.paths ?? {})) {
    for (const [m, def] of Object.entries(methodsObj ?? {})) {
      const upper = m.toUpperCase();
      if (!["GET", "POST", "PUT", "PATCH", "DELETE"].includes(upper)) continue;
      openapiOpCount++;
      const relPath = p.startsWith("/v2/") ? p.slice(3) : p;
      const routeKey = `${upper} ${relPath}`;
      if (!seenRouteKeys.has(routeKey)) {
        fail(`OpenAPI route missing from sdk-operations.json: ${routeKey} (${def?.operationId ?? "no-id"})`);
      }
    }
  }

  // Verify counts block matches actuals
  const expectedCounts = {
    total_operations: operations.length,
    resources: (opsDoc.resources ?? []).length,
    paginated: operations.filter((o) => o.pagination !== null).length,
    multipart: operations.filter((o) => o.content_type === "multipart/form-data").length,
    form_urlencoded: operations.filter((o) => o.content_type === "application/x-www-form-urlencoded").length,
    public_or_oauth2: operations.filter((o) => o.auth !== "bearer").length,
    deprecated: operations.filter((o) => o.deprecated).length,
  };
  for (const [k, v] of Object.entries(expectedCounts)) {
    if (opsDoc.counts?.[k] !== v) {
      fail(`counts.${k} mismatch in sdk-operations.json: declared=${opsDoc.counts?.[k]}, actual=${v}`);
    }
  }

  notes.push(
    `Spec verified: ${operations.length}/${endpoints.length} operations across ${expectedCounts.resources} resources ` +
    `(OpenAPI: ${openapiOpCount}, paginated: ${expectedCounts.paginated}, multipart: ${expectedCounts.multipart}, ` +
    `form: ${expectedCounts.form_urlencoded}, public/oauth2: ${expectedCounts.public_or_oauth2}, deprecated: ${expectedCounts.deprecated})`
  );
}

function verifyTestVectors() {
  const vectors = readJson("spec/test-vectors.json");
  if (!vectors) return;

  const a = vectors.webhooks?.scheme_a_standard;
  if (!a) {
    fail("Missing webhooks.scheme_a_standard in spec/test-vectors.json");
  } else {
    const expectedA =
      "v1," +
      crypto
        .createHmac("sha256", Buffer.from(a.secret, "utf8"))
        .update(`${a.webhook_id}.${a.timestamp}.${a.payload}`, "utf8")
        .digest("base64");
    if (expectedA !== a.expected_signature) {
      fail(`Scheme A webhook test vector mismatch: expected ${expectedA}, got ${a.expected_signature}`);
    }
    const expectedAlt =
      "v1," +
      crypto
        .createHmac("sha256", Buffer.from(a.rotated_secret, "utf8"))
        .update(`${a.webhook_id}.${a.timestamp}.${a.payload}`, "utf8")
        .digest("base64");
    if (`${expectedAlt} ${expectedA}` !== a.rotated_signature_header) {
      fail("Scheme A rotated_signature_header mismatch in spec/test-vectors.json");
    }
  }

  const b = vectors.webhooks?.scheme_b_legacy;
  if (!b) {
    fail("Missing webhooks.scheme_b_legacy in spec/test-vectors.json");
  } else {
    const expectedB =
      "sha256=" +
      crypto
        .createHmac("sha256", Buffer.from(b.secret, "utf8"))
        .update(b.payload, "utf8")
        .digest("hex");
    if (expectedB !== b.expected_signature) {
      fail(`Scheme B webhook test vector mismatch: expected ${expectedB}, got ${b.expected_signature}`);
    }
  }

  notes.push("Webhook test vectors (Scheme A full whsec_ + Scheme B sha256) cryptographically verified via Node crypto");
}

function walkFiles(dir, result = []) {
  if (!fs.existsSync(dir)) return result;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if ([".git", "node_modules", ".venv", "venv", "vendor", "dist", "__pycache__", ".pytest_cache", ".mypy_cache", "bin", "obj", "target"].includes(entry.name)) {
      continue;
    }
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walkFiles(full, result);
    } else {
      result.push(full);
    }
  }
  return result;
}

function verifyBrandAndSecurityHygiene() {
  const files = walkFiles(ROOT);
  const skipFiles = new Set([
    "spec/openapi.json",
    "spec/api-v2-endpoints.json",
    "spec/sdk-operations.json",
    "scripts/parity-check.mjs",
  ]);
  const textExts = new Set([".md", ".ts", ".js", ".mjs", ".cjs", ".py", ".go", ".php", ".cs", ".csproj", ".java", ".xml", ".json", ".toml", ".yml", ".yaml", ".sh"]);

  for (const full of files) {
    const rel = path.relative(ROOT, full).split(path.sep).join("/");
    if (skipFiles.has(rel)) continue;
    const ext = path.extname(full);
    if (!textExts.has(ext) && path.basename(full) !== "LICENSE") continue;

    const content = fs.readFileSync(full, "utf8");

    // 1. Never reference unrelated github.com/GigStack org (except inside explicit "never github.com/GigStack" policy notes)
    const lines = content.split("\n");
    lines.forEach((line, idx) => {
      if (/github\.com\/GigStack/i.test(line) && !/never\s+.*github\.com\/GigStack/i.test(line)) {
        fail(`Forbidden unrelated org reference in ${rel}:${idx + 1}: ${line.trim()}`);
      }
      // 2. Never use camel-capped "GigStack" anywhere (except inside explicit "never use `GigStack`" policy notes)
      if (/GigStack/.test(line) && !/never\s+.*GigStack|forbids\s+.*GigStack/i.test(line)) {
        fail(`Brand violation ("GigStack") in ${rel}:${idx + 1}: ${line.trim()}`);
      }
      // 3. In Markdown prose (outside fenced code blocks and inline code), flag capitalized "Gigstack"
      if (ext === ".md") {
        // Checked below with code-fence state
      }
      // 4. Flag accidental live secret tokens
      if (/\b(sk_live_[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|npm_[A-Za-z0-9]{20,}|pypi-[A-Za-z0-9_-]{20,})\b/.test(line)) {
        fail(`Potential committed secret in ${rel}:${idx + 1}`);
      }
    });

    if (ext === ".md") {
      let inFence = false;
      lines.forEach((line, idx) => {
        if (/^\s*```/.test(line)) {
          inFence = !inFence;
          return;
        }
        if (inFence) return;
        const stripped = line.replace(/`[^`]*`/g, "");
        if (/\bGigstack\b/.test(stripped)) {
          fail(`Brand violation (capitalized "Gigstack" in Markdown prose) in ${rel}:${idx + 1}: ${line.trim()}`);
        }
      });
    }
  }

  notes.push(`Brand & security hygiene verified across ${files.length} repository files`);
}

function runCommand(label, cmd, cmdArgs, cwd, extraEnv = {}) {
  const res = spawnSync(cmd, cmdArgs, {
    cwd,
    env: { ...process.env, ...extraEnv },
    encoding: "utf8",
    stdio: "pipe",
    // On Windows, npm and mvn are scripts and only start through a shell.
    shell: process.platform === "win32",
  });
  if (res.status !== 0) {
    fail(
      `${label} failed (exit ${res.status}):\n` +
      `${(res.stdout || "").slice(-2000)}\n${(res.stderr || "").slice(-2000)}`
    );
    return false;
  }
  notes.push(`${label}: PASSED`);
  return true;
}

function verifySdkParity(sdk) {
  const dir = path.join(ROOT, "sdks", sdk);
  if (!fs.existsSync(dir)) {
    if (sdkFilter) {
      fail(`Requested SDK directory not found: sdks/${sdk}`);
    } else {
      notes.push(`sdks/${sdk}: not present yet (skipped)`);
    }
    return;
  }

  if (sdk === "typescript") {
    const pkg = readJson("sdks/typescript/package.json");
    if (pkg?.dependencies && Object.keys(pkg.dependencies).length > 0) {
      fail(`TypeScript SDK must have 0 runtime dependencies, found: ${Object.keys(pkg.dependencies).join(", ")}`);
    }
    runCommand("TypeScript 378/378 parity test", "npm", ["test"], dir);
  } else if (sdk === "python") {
    runCommand("Python 378/378 parity test", "uv", ["run", "pytest", "tests/test_parity.py", "-q"], dir);
  } else if (sdk === "go") {
    runCommand("Go 378/378 parity test", "go", ["test", "-v", "-run", "TestParity", "./..."], dir);
  } else if (sdk === "php") {
    const php84Bin = "/opt/homebrew/opt/php@8.4/bin";
    const envPath = fs.existsSync(php84Bin) ? `${php84Bin}:${process.env.PATH}` : process.env.PATH;
    runCommand("PHP 378/378 parity test", "vendor/bin/phpunit", ["tests/ParityTest.php"], dir, { PATH: envPath });
  } else if (sdk === "csharp") {
    runCommand("C# 378/378 parity test", "dotnet", ["test", "tests", "-f", "net10.0", "--filter", "ParityTests"], dir);
  } else if (sdk === "java") {
    runCommand("Java 378/378 parity test", "mvn", ["-B", "-q", "test", "-Dtest=ParityTest"], dir);
  } else {
    fail(`Unknown SDK: ${sdk}`);
  }
}

verifySpecIntegrity();
verifyTestVectors();
verifyBrandAndSecurityHygiene();

if (!specOnly) {
  const targets = sdkFilter ? [sdkFilter] : ["typescript", "python", "go", "php", "csharp", "java"];
  for (const t of targets) {
    verifySdkParity(t);
  }
}

for (const n of notes) {
  console.log(`[ok] ${n}`);
}
if (errors.length > 0) {
  console.error(`\n[FAIL] ${errors.length} check(s) failed:`);
  for (const e of errors) {
    console.error(`  - ${e}`);
  }
  process.exit(1);
}
console.log("\n[PASS] All parity-check gates passed.");
