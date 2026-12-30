/**
 * Typed error hierarchy and 5-shape API v2 error normalizer for gigstack.
 */

export const NON_TRANSIENT_RATE_LIMIT_CODES: ReadonlySet<string> = new Set([
  "credit_limit",
  "test_stamp_limit",
  "daily_limit_exceeded",
]);

export interface GigstackErrorOptions {
  statusCode?: number;
  code?: string | null;
  details?: unknown;
  rawBody?: unknown;
  headers?: Record<string, string>;
  requestId?: string;
  cause?: unknown;
}

/**
 * Base error class for all errors raised by the gigstack TypeScript SDK.
 */
export class GigstackError extends Error {
  readonly statusCode?: number;
  readonly code?: string | null;
  readonly details?: unknown;
  readonly rawBody?: unknown;
  readonly headers?: Record<string, string>;
  readonly requestId?: string;

  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options.cause !== undefined ? { cause: options.cause } : undefined);
    this.name = "GigstackError";
    if (options.statusCode !== undefined) this.statusCode = options.statusCode;
    if (options.code !== undefined) this.code = options.code;
    if (options.details !== undefined) this.details = options.details;
    if (options.rawBody !== undefined) this.rawBody = options.rawBody;
    if (options.headers !== undefined) this.headers = options.headers;
    if (options.requestId !== undefined) this.requestId = options.requestId;
    Object.setPrototypeOf(this, new.target.prototype);
  }
}

/** HTTP 401 or missing API key on an authenticated endpoint. */
export class AuthenticationError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "AuthenticationError";
  }
}

/** HTTP 403 — revoked key, plan gate, livemode mismatch, or missing Connect entitlement. */
export class PermissionError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "PermissionError";
  }
}

/** HTTP 404 — resource or target team not found. */
export class NotFoundError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "NotFoundError";
  }
}

/** HTTP 400, 422, or client-side input/URL/path/idempotency/team validation error. */
export class ValidationError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "ValidationError";
  }
}

/** HTTP 409 — stale generation/revision, idempotency conflict, or cost mismatch. */
export class ConflictError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "ConflictError";
  }
}

/** HTTP 423 — frozen team or pending deletion blocking writes. */
export class LockedError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "LockedError";
  }
}

export interface RateLimitErrorOptions extends GigstackErrorOptions {
  retryAfter?: number;
}

/**
 * HTTP 429 — transient rate limit or non-transient business quota
 * (`credit_limit`, `test_stamp_limit`, `daily_limit_exceeded`).
 */
export class RateLimitError extends GigstackError {
  readonly retryAfter?: number;
  readonly retryable: boolean;

  constructor(message: string, options: RateLimitErrorOptions = {}) {
    super(message, options);
    this.name = "RateLimitError";
    if (options.retryAfter !== undefined) this.retryAfter = options.retryAfter;
    this.retryable = !(
      typeof options.code === "string" && NON_TRANSIENT_RATE_LIMIT_CODES.has(options.code)
    );
  }
}

/** HTTP 5xx, 410/412/413/428, and HTTP 200 responses with `{ success: false }`. */
export class ApiError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "ApiError";
  }
}

export type TimeoutOutcome = "not_received" | "unknown";

export interface TimeoutErrorOptions extends GigstackErrorOptions {
  outcome?: TimeoutOutcome;
}

/** Client-side request timeout error. */
export class TimeoutError extends GigstackError {
  readonly outcome: TimeoutOutcome;

  constructor(message: string, options: TimeoutErrorOptions = {}) {
    super(message, options);
    this.name = "TimeoutError";
    this.outcome = options.outcome ?? "unknown";
  }
}

export interface ConnectionErrorOptions extends GigstackErrorOptions {
  isRedirect?: boolean;
}

/** Network, DNS, TLS error, or blocked HTTP redirect. */
export class ConnectionError extends GigstackError {
  readonly isRedirect: boolean;

  constructor(message: string, options: ConnectionErrorOptions = {}) {
    super(message, options);
    this.name = "ConnectionError";
    this.isRedirect = options.isRedirect ?? false;
  }
}

/** Webhook signature header, HMAC verification, or timestamp replay error. */
export class WebhookSignatureError extends GigstackError {
  constructor(message: string, options: GigstackErrorOptions = {}) {
    super(message, options);
    this.name = "WebhookSignatureError";
  }
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

/**
 * Parse a `Retry-After` HTTP header into seconds (delta-seconds or HTTP-date).
 */
export function parseRetryAfter(
  headerValue: string | undefined,
  nowMs: number = Date.now(),
): number | undefined {
  if (!headerValue) return undefined;
  const trimmed = headerValue.trim();
  if (!trimmed) return undefined;
  if (/^\d+(\.\d+)?$/.test(trimmed)) {
    const secs = Number(trimmed);
    return Number.isFinite(secs) && secs >= 0 ? secs : undefined;
  }
  const dateMs = Date.parse(trimmed);
  if (!Number.isNaN(dateMs)) {
    const diffSecs = Math.max(0, Math.ceil((dateMs - nowMs) / 1000));
    return diffSecs;
  }
  return undefined;
}

function normalizeHeaders(
  headers?: Headers | Record<string, string> | null,
): Record<string, string> | undefined {
  if (!headers) return undefined;
  const result: Record<string, string> = {};
  if (typeof Headers !== "undefined" && headers instanceof Headers) {
    headers.forEach((value, key) => {
      result[key.toLowerCase()] = value;
    });
  } else {
    for (const [key, value] of Object.entries(headers)) {
      if (typeof value === "string") {
        result[key.toLowerCase()] = value;
      }
    }
  }
  return result;
}

function extractRequestId(headers?: Record<string, string>): string | undefined {
  if (!headers) return undefined;
  return (
    headers["x-request-id"] ??
    headers["x-correlation-id"] ??
    headers["x-cloud-trace-context"] ??
    undefined
  );
}

function formatDetailsList(items: unknown[]): string {
  return items
    .map((item) => {
      if (typeof item === "string") return item;
      if (isRecord(item)) {
        const path = typeof item.path === "string" ? item.path : undefined;
        const msg = typeof item.message === "string" ? item.message : undefined;
        if (path && msg) return `${path}: ${msg}`;
        if (msg) return msg;
      }
      try {
        return JSON.stringify(item);
      } catch {
        return String(item);
      }
    })
    .join("; ");
}

/**
 * Parse and normalize all 5 gigstack API v2 wire error shapes (plus non-JSON fallback
 * and HTTP 200 `{ success: false }`) into the appropriate typed `GigstackError` subclass.
 */
export function parseApiError(
  statusCode: number,
  rawBody: unknown,
  headers?: Headers | Record<string, string> | null,
): GigstackError {
  const normalizedHeaders = normalizeHeaders(headers);
  const requestId = extractRequestId(normalizedHeaders);
  const retryAfter = parseRetryAfter(normalizedHeaders?.["retry-after"]);

  let code: string | null = null;
  let message = `gigstack API request failed with status ${statusCode}`;
  let details: unknown;

  if (typeof rawBody === "string") {
    const trimmed = rawBody.trim();
    if (trimmed) {
      try {
        const parsed: unknown = JSON.parse(trimmed);
        return parseApiError(statusCode, parsed, normalizedHeaders);
      } catch {
        message = trimmed;
      }
    }
  } else if (isRecord(rawBody)) {
    const errField = rawBody.error;
    const msgField = rawBody.message;
    const errorsField = rawBody.errors;
    const errDescField = rawBody.error_description;

    // Shape 1: Standardized API v2 `{ success: false, error: { code, message, details } }`
    if (isRecord(errField)) {
      if (typeof errField.code === "string") code = errField.code;
      else if (typeof errField.code === "number") code = String(errField.code);
      if (typeof errField.message === "string" && errField.message.length > 0) {
        message = errField.message;
      }
      if (errField.details !== undefined) {
        details = errField.details;
      }
    }
    // Shape 4: CFDI / PAC stamping `{ message: { error: "...", code: "CFDI40143" } }`
    else if (isRecord(msgField)) {
      if (typeof msgField.code === "string") code = msgField.code;
      else if (typeof msgField.code === "number") code = String(msgField.code);
      if (typeof msgField.error === "string" && msgField.error.length > 0) {
        message = msgField.error;
      } else if (typeof msgField.message === "string" && msgField.message.length > 0) {
        message = msgField.message;
      }
      details = msgField;
    }
    // Shape 3b: Legacy validator `{ message: ["field x is required"] }`
    else if (Array.isArray(msgField)) {
      details = msgField;
      const joined = formatDetailsList(msgField);
      if (joined) message = joined;
      if (typeof errField === "string") code = errField;
    }
    // Shape 3a: Legacy / draft validator `{ message: "Invalid body", errors: [...] }`
    else if (Array.isArray(errorsField)) {
      details = errorsField;
      if (typeof errField === "string") code = errField;
      if (typeof msgField === "string" && msgField.length > 0) {
        const joined = formatDetailsList(errorsField);
        message = joined ? `${msgField}: ${joined}` : msgField;
      } else {
        const joined = formatDetailsList(errorsField);
        if (joined) message = joined;
      }
    }
    // Shape 2 & 5: Auth/gateway `{ message, error?, error_description? }` or simple string `{ error: "cost_mismatch", message?, data? }`
    else {
      if (typeof errField === "string" && errField.length > 0) {
        if (/^[a-z0-9_.:-]+$/i.test(errField)) {
          code = errField;
        }
      } else if (typeof rawBody.code === "string" && rawBody.code.length > 0) {
        code = rawBody.code;
      }

      if (typeof msgField === "string" && msgField.length > 0) {
        message = msgField;
      } else if (typeof errDescField === "string" && errDescField.length > 0) {
        message = errDescField;
      } else if (typeof errField === "string" && errField.length > 0) {
        message = errField;
      }

      if (rawBody.details !== undefined) {
        details = rawBody.details;
      } else if (rawBody.data !== undefined && errField !== undefined) {
        details = rawBody.data;
      } else if (
        typeof errDescField === "string" &&
        errDescField.length > 0 &&
        errDescField !== message
      ) {
        details = errDescField;
      }
    }
  }

  const opts: GigstackErrorOptions = {
    statusCode,
    code,
    details,
    rawBody,
    headers: normalizedHeaders,
    requestId,
  };

  switch (statusCode) {
    case 400:
    case 422:
      return new ValidationError(message, opts);
    case 401:
      return new AuthenticationError(message, opts);
    case 403:
      return new PermissionError(message, opts);
    case 404:
      return new NotFoundError(message, opts);
    case 409:
      return new ConflictError(message, opts);
    case 423:
      return new LockedError(message, opts);
    case 429:
      return new RateLimitError(message, { ...opts, retryAfter });
    default:
      return new ApiError(message, opts);
  }
}
