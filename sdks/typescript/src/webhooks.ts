/**
 * Zero-dependency, runtime-agnostic webhook signature verification for gigstack.
 *
 * Supports BOTH gigstack webhook signing schemes:
 * - Scheme A (Standard / Svix-style): `Webhook-Id`, `Webhook-Timestamp`, `Webhook-Signature`
 *   using the COMPLETE UTF-8 secret including `whsec_` (never strip or base64-decode!).
 * - Scheme B (Legacy SAT & batch events): `X-Gigstack-Signature: sha256=<hex>`.
 *
 * Works synchronously in Node 18+, Bun, Deno, Cloudflare Workers, and browsers.
 */

import { WebhookSignatureError } from "./errors.js";
import { encodeBase64 } from "./files.js";

export type WebhookHeaders = Headers | Record<string, string | string[] | undefined>;

export interface VerifyWebhookOptions {
  /** Maximum allowed timestamp skew in seconds (default: 300; set to 0 to disable). */
  toleranceSeconds?: number;
  /** Override current Unix timestamp in seconds (for deterministic testing). */
  now?: number;
}

export interface WebhookEvent<TData = Record<string, unknown>> {
  id?: string;
  type?: string;
  event?: string;
  created?: number;
  created_at?: number;
  livemode?: boolean;
  data?: TData;
  [key: string]: unknown;
}

// --- Pure TypeScript FIPS 180-4 SHA-256 + RFC 2104 HMAC-SHA256 (0 dependencies) ---

const SHA256_K = new Uint32Array([
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
  0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
  0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
  0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
  0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
  0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
  0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
  0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
]);

function rotr(x: number, n: number): number {
  return (x >>> n) | (x << (32 - n));
}

function sha256(message: Uint8Array): Uint8Array {
  const len = message.length;
  const bitLenHi = Math.floor((len * 8) / 0x100000000);
  const bitLenLo = (len * 8) >>> 0;

  const padLen = (64 - ((len + 9) % 64)) % 64;
  const totalLen = len + 1 + padLen + 8;
  const padded = new Uint8Array(totalLen);
  padded.set(message);
  padded[len] = 0x80;

  const view = new DataView(padded.buffer);
  view.setUint32(totalLen - 8, bitLenHi, false);
  view.setUint32(totalLen - 4, bitLenLo, false);

  let h0 = 0x6a09e667;
  let h1 = 0xbb67ae85;
  let h2 = 0x3c6ef372;
  let h3 = 0xa54ff53a;
  let h4 = 0x510e527f;
  let h5 = 0x9b05688c;
  let h6 = 0x1f83d9ab;
  let h7 = 0x5be0cd19;

  const w = new Uint32Array(64);

  for (let offset = 0; offset < totalLen; offset += 64) {
    for (let i = 0; i < 16; i++) {
      w[i] = view.getUint32(offset + i * 4, false);
    }
    for (let i = 16; i < 64; i++) {
      const w15 = w[i - 15]!;
      const w2 = w[i - 2]!;
      const s0 = rotr(w15, 7) ^ rotr(w15, 18) ^ (w15 >>> 3);
      const s1 = rotr(w2, 17) ^ rotr(w2, 19) ^ (w2 >>> 10);
      w[i] = (w[i - 16]! + s0 + w[i - 7]! + s1) >>> 0;
    }

    let a = h0;
    let b = h1;
    let c = h2;
    let d = h3;
    let e = h4;
    let f = h5;
    let g = h6;
    let h = h7;

    for (let i = 0; i < 64; i++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const temp1 = (h + S1 + ch + SHA256_K[i]! + w[i]!) >>> 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const temp2 = (S0 + maj) >>> 0;

      h = g;
      g = f;
      f = e;
      e = (d + temp1) >>> 0;
      d = c;
      c = b;
      b = a;
      a = (temp1 + temp2) >>> 0;
    }

    h0 = (h0 + a) >>> 0;
    h1 = (h1 + b) >>> 0;
    h2 = (h2 + c) >>> 0;
    h3 = (h3 + d) >>> 0;
    h4 = (h4 + e) >>> 0;
    h5 = (h5 + f) >>> 0;
    h6 = (h6 + g) >>> 0;
    h7 = (h7 + h) >>> 0;
  }

  const digest = new Uint8Array(32);
  const outView = new DataView(digest.buffer);
  outView.setUint32(0, h0, false);
  outView.setUint32(4, h1, false);
  outView.setUint32(8, h2, false);
  outView.setUint32(12, h3, false);
  outView.setUint32(16, h4, false);
  outView.setUint32(20, h5, false);
  outView.setUint32(24, h6, false);
  outView.setUint32(28, h7, false);
  return digest;
}

function hmacSha256(key: Uint8Array, message: Uint8Array): Uint8Array {
  const blockSize = 64;
  let normalizedKey = key;
  if (normalizedKey.length > blockSize) {
    normalizedKey = sha256(normalizedKey);
  }
  const keyBlock = new Uint8Array(blockSize);
  keyBlock.set(normalizedKey);

  const oKeyPad = new Uint8Array(blockSize + 32);
  const iKeyPad = new Uint8Array(blockSize + message.length);
  for (let i = 0; i < blockSize; i++) {
    oKeyPad[i] = keyBlock[i]! ^ 0x5c;
    iKeyPad[i] = keyBlock[i]! ^ 0x36;
  }
  iKeyPad.set(message, blockSize);
  const innerHash = sha256(iKeyPad);
  oKeyPad.set(innerHash, blockSize);
  return sha256(oKeyPad);
}

function toHex(bytes: Uint8Array): string {
  let hex = "";
  for (let i = 0; i < bytes.length; i++) {
    hex += bytes[i]!.toString(16).padStart(2, "0");
  }
  return hex;
}

/** Constant-time byte comparison to prevent timing side channels. */
function timingSafeEqualBytes(a: Uint8Array, b: Uint8Array): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) {
    diff |= a[i]! ^ b[i]!;
  }
  return diff === 0;
}

const textEncoder = new TextEncoder();
const textDecoder = new TextDecoder("utf-8", { fatal: false });

function toUtf8Bytes(input: string | Uint8Array): Uint8Array {
  return typeof input === "string" ? textEncoder.encode(input) : input;
}

function getHeader(headers: WebhookHeaders, name: string): string | undefined {
  const target = name.toLowerCase();
  if (typeof Headers !== "undefined" && headers instanceof Headers) {
    return headers.get(name) ?? undefined;
  }
  for (const [key, val] of Object.entries(headers)) {
    if (key.toLowerCase() === target) {
      if (Array.isArray(val)) return val[0];
      return val;
    }
  }
  return undefined;
}

function concatBytes(a: Uint8Array, b: Uint8Array): Uint8Array {
  const out = new Uint8Array(a.length + b.length);
  out.set(a, 0);
  out.set(b, a.length);
  return out;
}

/**
 * Verify a Scheme A (standard Svix-style) gigstack webhook signature.
 *
 * IMPORTANT: Uses the COMPLETE UTF-8 secret string including `whsec_` as the HMAC-SHA256 key.
 * Do NOT strip `whsec_` or base64-decode it.
 */
export function verifyStandardSignature(
  payload: string | Uint8Array,
  headers: WebhookHeaders,
  secret: string,
  options: VerifyWebhookOptions = {},
): true {
  if (!secret || typeof secret !== "string") {
    throw new WebhookSignatureError("Webhook signing secret is required");
  }

  const webhookId = getHeader(headers, "Webhook-Id");
  const timestamp = getHeader(headers, "Webhook-Timestamp");
  const signatureHeader = getHeader(headers, "Webhook-Signature");

  if (!webhookId || !timestamp || !signatureHeader) {
    throw new WebhookSignatureError(
      "Missing required standard webhook headers (Webhook-Id, Webhook-Timestamp, Webhook-Signature)",
    );
  }

  if (!/^-?\d+$/.test(timestamp.trim())) {
    throw new WebhookSignatureError(`Invalid Webhook-Timestamp header: "${timestamp}"`);
  }

  const parsedTs = Number.parseInt(timestamp.trim(), 10);
  const tolerance = options.toleranceSeconds ?? 300;
  if (tolerance > 0) {
    const nowSec = options.now ?? Math.floor(Date.now() / 1000);
    if (Math.abs(nowSec - parsedTs) > tolerance) {
      throw new WebhookSignatureError(
        `Webhook timestamp outside tolerance (${tolerance}s): received ${parsedTs}, current ${nowSec}`,
      );
    }
  }

  const prefixBytes = textEncoder.encode(`${webhookId}.${timestamp.trim()}.`);
  const payloadBytes = toUtf8Bytes(payload);
  const signedMessage = concatBytes(prefixBytes, payloadBytes);
  const secretBytes = textEncoder.encode(secret);

  const expectedDigest = hmacSha256(secretBytes, signedMessage);
  const expectedToken = `v1,${encodeBase64(expectedDigest)}`;
  const expectedTokenBytes = textEncoder.encode(expectedToken);

  const candidates = signatureHeader
    .trim()
    .split(/\s+/)
    .filter((token) => token.length > 0);

  for (const candidate of candidates) {
    if (!candidate.startsWith("v1,")) continue;
    const candidateBytes = textEncoder.encode(candidate);
    if (timingSafeEqualBytes(expectedTokenBytes, candidateBytes)) {
      return true;
    }
  }

  throw new WebhookSignatureError("Invalid standard webhook signature");
}

/**
 * Verify a Scheme B (legacy `X-Gigstack-Signature: sha256=<hex>`) webhook signature
 * used by legacy SAT and batch completion endpoints.
 */
export function verifyLegacySignature(
  payload: string | Uint8Array,
  headers: WebhookHeaders,
  secret: string,
): true {
  if (!secret || typeof secret !== "string") {
    throw new WebhookSignatureError("Webhook signing secret is required");
  }

  const signatureHeader = getHeader(headers, "X-Gigstack-Signature");
  if (!signatureHeader) {
    throw new WebhookSignatureError("Missing required legacy header: X-Gigstack-Signature");
  }

  const payloadBytes = toUtf8Bytes(payload);
  const secretBytes = textEncoder.encode(secret);
  const expected = `sha256=${toHex(hmacSha256(secretBytes, payloadBytes))}`;

  const expectedBytes = textEncoder.encode(expected);
  const providedBytes = textEncoder.encode(signatureHeader.trim().toLowerCase());

  if (!timingSafeEqualBytes(expectedBytes, providedBytes)) {
    throw new WebhookSignatureError("Invalid legacy webhook signature");
  }

  return true;
}

/**
 * Auto-detect and verify a gigstack webhook signature (Scheme A preferred, Scheme B fallback).
 */
export function verifySignature(
  payload: string | Uint8Array,
  headers: WebhookHeaders,
  secret: string,
  options: VerifyWebhookOptions = {},
): true {
  const hasStandard =
    getHeader(headers, "Webhook-Signature") !== undefined ||
    (getHeader(headers, "Webhook-Id") !== undefined &&
      getHeader(headers, "Webhook-Timestamp") !== undefined);

  if (hasStandard) {
    return verifyStandardSignature(payload, headers, secret, options);
  }

  if (getHeader(headers, "X-Gigstack-Signature") !== undefined) {
    return verifyLegacySignature(payload, headers, secret);
  }

  throw new WebhookSignatureError(
    "Missing webhook signature headers (expected Webhook-Signature or X-Gigstack-Signature)",
  );
}

/**
 * Verify the webhook signature and parse the raw payload as a JSON event object.
 */
export function constructEvent<T extends WebhookEvent = WebhookEvent>(
  payload: string | Uint8Array,
  headers: WebhookHeaders,
  secret: string,
  options: VerifyWebhookOptions = {},
): T {
  verifySignature(payload, headers, secret, options);
  const text = typeof payload === "string" ? payload : textDecoder.decode(payload);
  try {
    return JSON.parse(text) as T;
  } catch (err) {
    throw new WebhookSignatureError("Invalid JSON webhook payload", { cause: err });
  }
}

export const webhooksHelper = {
  verifySignature,
  verifyStandardSignature,
  verifyLegacySignature,
  constructEvent,
};
