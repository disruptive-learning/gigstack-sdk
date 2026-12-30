#!/usr/bin/env node
/**
 * Check or sync spec/openapi.json against ../backend/docs/api/openapi.json.
 *
 * Usage:
 *   node scripts/sync-spec.mjs --check   # Exits non-zero if backend OpenAPI drifted
 *   node scripts/sync-spec.mjs --write   # Copies ../backend/docs/api/openapi.json -> spec/openapi.json
 */

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const SPEC_OPENAPI = path.join(ROOT, "spec", "openapi.json");
const BACKEND_OPENAPI = path.resolve(ROOT, "..", "backend", "docs", "api", "openapi.json");

const mode = process.argv.includes("--write") ? "write" : "check";

if (!fs.existsSync(BACKEND_OPENAPI)) {
  console.error(`Backend OpenAPI spec not found at: ${BACKEND_OPENAPI}`);
  console.error("Run this from a gigstack-workspace checkout where backend/ is cloned beside gigstack-sdk/.");
  process.exit(2);
}

const sha = (file) => crypto.createHash("sha256").update(fs.readFileSync(file)).digest("hex");

if (mode === "write") {
  fs.copyFileSync(BACKEND_OPENAPI, SPEC_OPENAPI);
  console.log(`Synced ${SPEC_OPENAPI} from ${BACKEND_OPENAPI} (sha256: ${sha(SPEC_OPENAPI).slice(0, 12)})`);
  process.exit(0);
}

if (!fs.existsSync(SPEC_OPENAPI)) {
  console.error(`Missing ${SPEC_OPENAPI}. Run: node scripts/sync-spec.mjs --write`);
  process.exit(1);
}

const localHash = sha(SPEC_OPENAPI);
const backendHash = sha(BACKEND_OPENAPI);

if (localHash !== backendHash) {
  console.error("Drift detected between spec/openapi.json and backend/docs/api/openapi.json!");
  console.error(`  spec/openapi.json:              ${localHash}`);
  console.error(`  backend/docs/api/openapi.json:  ${backendHash}`);
  console.error("Run `node scripts/sync-spec.mjs --write`, update spec/api-v2-endpoints.json & spec/sdk-operations.json, then run `node scripts/parity-check.mjs`.");
  process.exit(1);
}

console.log(`[ok] spec/openapi.json matches backend/docs/api/openapi.json (sha256: ${localHash.slice(0, 12)})`);
