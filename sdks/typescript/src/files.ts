/**
 * Multipart upload builder and binary file download helpers (0 runtime dependencies).
 */

import { ApiError } from "./errors.js";

export interface FileUpload {
  /** File name sent in multipart `Content-Disposition`. */
  filename: string;
  /** Raw file contents as bytes, ArrayBuffer, Blob, or UTF-8 string. */
  content: Uint8Array | ArrayBuffer | Blob | string;
  /** Optional MIME type (defaults to `application/octet-stream`). */
  contentType?: string;
}

export interface BinaryFile {
  /** Decoded raw file bytes. */
  data: Uint8Array;
  /** Filename reported by the API or sensible fallback. */
  filename: string;
  /** MIME content type (e.g. `application/pdf`, `application/xml`, `application/zip`). */
  contentType: string;
}

export function isFileUpload(value: unknown): value is FileUpload {
  return (
    typeof value === "object" &&
    value !== null &&
    typeof (value as FileUpload).filename === "string" &&
    "content" in value &&
    (value as FileUpload).content !== undefined
  );
}

function toBlobPart(content: Uint8Array | ArrayBuffer | Blob | string, contentType: string): Blob {
  if (typeof content === "string") {
    return new Blob([content], { type: contentType });
  }
  if (content instanceof ArrayBuffer) {
    return new Blob([content], { type: contentType });
  }
  if (content instanceof Uint8Array) {
    // Copy into a plain ArrayBuffer-backed Uint8Array for strict BlobPart compatibility across TS libs
    const copy = new Uint8Array(content.byteLength);
    copy.set(content);
    return new Blob([copy], { type: contentType });
  }
  return content;
}

/**
 * Serialize a field map containing `FileUpload`, `Blob`, `Uint8Array`, or scalar fields
 * into a standard Web `FormData` instance (never sets manual boundary headers).
 */
export function buildMultipartFormData(fields: Record<string, unknown>): FormData {
  const form = new FormData();
  for (const [key, value] of Object.entries(fields)) {
    if (value === undefined || value === null) continue;
    if (isFileUpload(value)) {
      const mime = value.contentType ?? "application/octet-stream";
      const blob = toBlobPart(value.content, mime);
      form.append(key, blob, value.filename);
    } else if (typeof Blob !== "undefined" && value instanceof Blob) {
      form.append(key, value);
    } else if (value instanceof Uint8Array) {
      const blob = toBlobPart(value, "application/octet-stream");
      form.append(key, blob, `${key}.bin`);
    } else if (value instanceof ArrayBuffer) {
      const blob = toBlobPart(value, "application/octet-stream");
      form.append(key, blob, `${key}.bin`);
    } else if (typeof value === "object") {
      form.append(key, JSON.stringify(value));
    } else {
      form.append(key, String(value));
    }
  }
  return form;
}

const BASE64_CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
const BASE64_LOOKUP = new Uint8Array(128).fill(255);
for (let i = 0; i < BASE64_CHARS.length; i++) {
  BASE64_LOOKUP[BASE64_CHARS.charCodeAt(i)] = i;
}

/**
 * Decode a base64 (or base64url) string to `Uint8Array` without Node-only dependencies.
 */
export function decodeBase64(input: string): Uint8Array {
  // Strip optional data URI prefix and whitespace
  const stripped = input.replace(/^data:[^;]+;base64,/i, "").replace(/[\r\n\s]+/g, "");
  const normalized = stripped.replace(/-/g, "+").replace(/_/g, "/");
  if (normalized.length === 0) return new Uint8Array(0);

  if (typeof Buffer !== "undefined") {
    const buf = Buffer.from(normalized, "base64");
    return new Uint8Array(buf.buffer, buf.byteOffset, buf.byteLength);
  }

  let padding = 0;
  if (normalized.endsWith("==")) padding = 2;
  else if (normalized.endsWith("=")) padding = 1;

  const padded =
    normalized.length % 4 === 0
      ? normalized
      : normalized + "=".repeat(4 - (normalized.length % 4));
  const outLen = (padded.length / 4) * 3 - padding;
  const out = new Uint8Array(Math.max(0, outLen));

  let outIdx = 0;
  for (let i = 0; i < padded.length; i += 4) {
    const c0 = padded.charCodeAt(i);
    const c1 = padded.charCodeAt(i + 1);
    const c2 = padded.charCodeAt(i + 2);
    const c3 = padded.charCodeAt(i + 3);
    const v0 = c0 < 128 ? (BASE64_LOOKUP[c0] ?? 0) : 0;
    const v1 = c1 < 128 ? (BASE64_LOOKUP[c1] ?? 0) : 0;
    const v2 = c2 === 61 ? 0 : c2 < 128 ? (BASE64_LOOKUP[c2] ?? 0) : 0;
    const v3 = c3 === 61 ? 0 : c3 < 128 ? (BASE64_LOOKUP[c3] ?? 0) : 0;

    const triple = (v0 << 18) | (v1 << 12) | (v2 << 6) | v3;
    if (outIdx < out.length) out[outIdx++] = (triple >> 16) & 0xff;
    if (outIdx < out.length) out[outIdx++] = (triple >> 8) & 0xff;
    if (outIdx < out.length) out[outIdx++] = triple & 0xff;
  }

  return out;
}

/**
 * Encode `Uint8Array` to standard base64 without Node-only dependencies.
 */
export function encodeBase64(bytes: Uint8Array): string {
  if (typeof Buffer !== "undefined") {
    return Buffer.from(bytes.buffer, bytes.byteOffset, bytes.byteLength).toString("base64");
  }
  let result = "";
  for (let i = 0; i < bytes.length; i += 3) {
    const b0 = bytes[i] ?? 0;
    const b1 = i + 1 < bytes.length ? (bytes[i + 1] ?? 0) : 0;
    const b2 = i + 2 < bytes.length ? (bytes[i + 2] ?? 0) : 0;
    const triple = (b0 << 16) | (b1 << 8) | b2;
    result += BASE64_CHARS[(triple >> 18) & 0x3f];
    result += BASE64_CHARS[(triple >> 12) & 0x3f];
    result += i + 1 < bytes.length ? BASE64_CHARS[(triple >> 6) & 0x3f] : "=";
    result += i + 2 < bytes.length ? BASE64_CHARS[triple & 0x3f] : "=";
  }
  return result;
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

/**
 * Extract a `BinaryFile` from any of gigstack's file response formats:
 * - Raw `Uint8Array` or UTF-8 string (e.g. `GET /v2/payroll/receipts/{id}/files?type=xml&format=raw`)
 * - Array of file entries `[{ content, filename, type }]` (invoices, retentions)
 * - Object with `files: [{ content, filename, type }]` (payroll JSON mode)
 * - Object with `content` base64 field (SAT bulk package ZIP)
 * - Object with `pdf` base64 field (SAT PDF generation)
 */
export function extractBinaryFile(
  payload: unknown,
  defaultFilename: string,
  defaultContentType: string,
  preferredMimeSubstring?: string,
): BinaryFile {
  if (payload instanceof Uint8Array) {
    return {
      data: payload,
      filename: defaultFilename,
      contentType: defaultContentType,
    };
  }

  if (typeof payload === "string") {
    const bytes = new TextEncoder().encode(payload);
    return {
      data: bytes,
      filename: defaultFilename,
      contentType: defaultContentType,
    };
  }

  if (Array.isArray(payload)) {
    const entry = pickFileEntry(payload, preferredMimeSubstring);
    if (entry) {
      return decodeFileEntry(entry, defaultFilename, defaultContentType);
    }
  }

  if (isRecord(payload)) {
    if (Array.isArray(payload.files)) {
      const entry = pickFileEntry(payload.files, preferredMimeSubstring);
      if (entry) {
        return decodeFileEntry(entry, defaultFilename, defaultContentType);
      }
    }
    if (typeof payload.content === "string") {
      return decodeFileEntry(payload, defaultFilename, defaultContentType);
    }
    if (typeof payload.pdf === "string") {
      return {
        data: decodeBase64(payload.pdf),
        filename:
          typeof payload.filename === "string" && payload.filename.length > 0
            ? payload.filename
            : defaultFilename,
        contentType: "application/pdf",
      };
    }
    if (typeof payload.xml === "string") {
      const isRawXml = payload.xml.trimStart().startsWith("<");
      return {
        data: isRawXml ? new TextEncoder().encode(payload.xml) : decodeBase64(payload.xml),
        filename:
          typeof payload.filename === "string" && payload.filename.length > 0
            ? payload.filename
            : defaultFilename,
        contentType: "application/xml",
      };
    }
  }

  throw new ApiError(`Unexpected file download response format for ${defaultFilename}`, {
    rawBody: payload,
  });
}

function pickFileEntry(
  entries: unknown[],
  preferredMimeSubstring?: string,
): Record<string, unknown> | undefined {
  const valid = entries.filter(isRecord);
  if (valid.length === 0) return undefined;
  if (preferredMimeSubstring) {
    const match = valid.find((item) => {
      const mime = String(item.type ?? item.content_type ?? item.mime_type ?? "").toLowerCase();
      const name = String(item.filename ?? "").toLowerCase();
      return mime.includes(preferredMimeSubstring) || name.endsWith(`.${preferredMimeSubstring}`);
    });
    if (match) return match;
  }
  return valid[0];
}

function decodeFileEntry(
  entry: Record<string, unknown>,
  defaultFilename: string,
  defaultContentType: string,
): BinaryFile {
  const content = entry.content;
  if (typeof content !== "string") {
    throw new ApiError(`File entry missing base64 content for ${defaultFilename}`, {
      rawBody: entry,
    });
  }
  const filename =
    typeof entry.filename === "string" && entry.filename.length > 0
      ? entry.filename
      : defaultFilename;
  const contentType =
    typeof entry.type === "string" && entry.type.length > 0
      ? entry.type
      : typeof entry.content_type === "string" && entry.content_type.length > 0
        ? entry.content_type
        : defaultContentType;

  const encoding = typeof entry.encoding === "string" ? entry.encoding.toLowerCase() : "base64";
  const data =
    encoding === "utf8" || encoding === "utf-8" || encoding === "raw"
      ? new TextEncoder().encode(content)
      : decodeBase64(content);

  return { data, filename, contentType };
}

/**
 * Parse a filename from a `Content-Disposition` header if present.
 */
export function parseContentDispositionFilename(header?: string): string | undefined {
  if (!header) return undefined;
  const utf8Match = /filename\*=UTF-8''([^;\s]+)/i.exec(header);
  if (utf8Match?.[1]) {
    try {
      return decodeURIComponent(utf8Match[1]);
    } catch {
      return utf8Match[1];
    }
  }
  const quotedMatch = /filename="([^"]+)"/i.exec(header);
  if (quotedMatch?.[1]) return quotedMatch[1];
  const bareMatch = /filename=([^;\s]+)/i.exec(header);
  if (bareMatch?.[1]) return bareMatch[1];
  return undefined;
}
