/**
 * Core Fetch HTTP transport with security guards, envelope unwrapping, timeouts, and safe retries.
 * Zero runtime dependencies — runs on Node 18+, Bun, Deno, Cloudflare Workers, and browsers.
 */

import {
  ApiError,
  AuthenticationError,
  ConnectionError,
  GigstackError,
  RateLimitError,
  TimeoutError,
  ValidationError,
  parseApiError,
} from "./errors.js";
import { buildMultipartFormData } from "./files.js";
import { Page, type PaginationStyle } from "./pagination.js";
import {
  DEFAULT_BASE_URL,
  DEFAULT_MAX_RETRIES,
  DEFAULT_TIMEOUT_MS,
  USER_AGENT,
} from "./version.js";

export type HttpMethod = "GET" | "POST" | "PUT" | "PATCH" | "DELETE" | "HEAD";
export type AuthMode = "bearer" | "none" | "oauth2_public";
export type UnwrapMode = "data" | "page" | "raw";
export type ContentTypeMode =
  | "application/json"
  | "multipart/form-data"
  | "application/x-www-form-urlencoded"
  | null;

export type QueryParamValue =
  | string
  | number
  | boolean
  | null
  | undefined
  | Array<string | number | boolean>;

export type QueryParams = Record<string, QueryParamValue>;

export type FetchLike = (input: string | URL, init?: RequestInit) => Promise<Response>;
export type SleepFn = (ms: number) => Promise<void>;

export interface GigstackOptions {
  /** API key or OAuth2 access token. Falls back to `GIGSTACK_API_KEY`. Optional for public/OAuth2 endpoints. */
  apiKey?: string;
  /** API v2 base URL. Falls back to `GIGSTACK_BASE_URL` or `https://api.gigstack.io/v2`. */
  baseUrl?: string;
  /** Default request timeout in milliseconds (default: 60000; configurable up to 600000+). */
  timeoutMs?: number;
  /** Maximum retry attempts for safe reads (default: 2). */
  maxRetries?: number;
  /** Default gigstack Connect target team ID (`?team=`). Falls back to `GIGSTACK_TEAM`. */
  team?: string;
  /** Default headers sent on every request (merged below `Authorization` and `User-Agent`). */
  defaultHeaders?: Record<string, string>;
  /** Custom Fetch implementation (defaults to `globalThis.fetch`). */
  fetch?: FetchLike;
  /** Injectable sleep function for retry backoff (for deterministic tests without real sleeps). */
  sleep?: SleepFn;
  /** Injectable PRNG returning `[0, 1)` for retry jitter (for deterministic tests). */
  random?: () => number;
}

export interface RequestOptions {
  /** Override Connect target team ID (`?team=`) for this request. */
  team?: string;
  /** Value for `Idempotency-Key` header (`^[A-Za-z0-9._:-]{8,128}$`). */
  idempotencyKey?: string;
  /** Per-request timeout override in milliseconds. */
  timeoutMs?: number;
  /** Per-request max retries override. */
  maxRetries?: number;
  /** Extra headers merged for this request. */
  headers?: Record<string, string>;
  /** External `AbortSignal` to cancel this request. */
  signal?: AbortSignal;
  /**
   * Opt-in to retry a write request (`POST`/`PUT`/`PATCH`/`DELETE`) on transient `429`/`502`/`503`/`504`.
   * Requires `idempotencyKey` to be set. Defaults to `false`.
   */
  retryWrites?: boolean;
  /** Additional query parameters merged into the request URL. */
  query?: QueryParams;
}

export interface RawRequestOptions extends RequestOptions {
  method: HttpMethod;
  path: string;
  pathParams?: Record<string, string>;
  body?: unknown;
  contentType?: ContentTypeMode;
  auth?: AuthMode;
  responseType?: "auto" | "json" | "text" | "bytes";
}

export interface RawResponse<T = unknown> {
  status: number;
  headers: Record<string, string>;
  data: T;
}

export interface OperationRequestConfig {
  method: HttpMethod;
  path: string;
  pathParams?: Record<string, string>;
  query?: QueryParams;
  body?: unknown;
  contentType?: ContentTypeMode;
  auth?: AuthMode;
  unwrapMode?: UnwrapMode;
  paginationStyle?: PaginationStyle;
  responseType?: "auto" | "json" | "text" | "bytes";
  options?: RequestOptions;
}

export const IDEMPOTENCY_KEY_REGEX = /^[A-Za-z0-9._:-]{8,128}$/;

const LOCALHOST_HOSTS = new Set(["localhost", "127.0.0.1", "[::1]", "::1"]);
const MAX_BACKOFF_MS = 30_000;
const BASE_BACKOFF_MS = 500;
const JITTER_MS = 250;

function readEnv(name: string): string | undefined {
  if (typeof process === "undefined" || !process.env) return undefined;
  const val = process.env[name];
  return typeof val === "string" && val.length > 0 ? val : undefined;
}

function defaultSleep(ms: number): Promise<void> {
  return new Promise((resolve) => {
    setTimeout(resolve, ms);
  });
}

/**
 * Validate and normalize the API base URL.
 * Allows `https://` everywhere and `http://` strictly on `localhost`, `127.0.0.1`, or `[::1]`.
 * Rejects embedded credentials, query strings, fragments, and unsupported schemes.
 */
export function validateBaseUrl(rawUrl: string): string {
  if (typeof rawUrl !== "string" || rawUrl.trim().length === 0) {
    throw new ValidationError("baseUrl must be a non-empty URL string");
  }

  let parsed: URL;
  try {
    parsed = new URL(rawUrl);
  } catch (err) {
    throw new ValidationError(`Invalid baseUrl: "${rawUrl}"`, { cause: err });
  }

  if (parsed.username || parsed.password) {
    throw new ValidationError("baseUrl must not contain embedded credentials");
  }
  if (parsed.search) {
    throw new ValidationError("baseUrl must not contain query parameters");
  }
  if (parsed.hash) {
    throw new ValidationError("baseUrl must not contain a URL fragment");
  }

  const protocol = parsed.protocol.toLowerCase();
  const hostname = parsed.hostname.toLowerCase();
  if (protocol === "http:") {
    if (!LOCALHOST_HOSTS.has(hostname)) {
      throw new ValidationError(
        `Insecure HTTP baseUrl is only permitted for localhost/127.0.0.1/[::1], got host "${hostname}"`,
      );
    }
  } else if (protocol !== "https:") {
    throw new ValidationError(`Unsupported baseUrl protocol "${protocol}"; expected "https:"`);
  }

  const normalized = parsed.toString().replace(/\/+$/, "");
  return normalized;
}

/**
 * Validate a single path parameter against traversal/injection and return its URL-encoded form.
 */
export function encodePathParam(name: string, value: string): string {
  if (typeof value !== "string" || value.length === 0) {
    throw new ValidationError(`Path parameter "${name}" must be a non-empty string`);
  }
  if (value === "." || value === "..") {
    throw new ValidationError(`Path parameter "${name}" contains disallowed traversal segment`);
  }
  if (/[\/\\?#]/.test(value)) {
    throw new ValidationError(`Path parameter "${name}" contains disallowed URL character`);
  }
  if (/%2e|%2f|%5c/i.test(value)) {
    throw new ValidationError(`Path parameter "${name}" contains disallowed percent-encoded traversal`);
  }
  if (/[\x00-\x1f\x7f]/.test(value)) {
    throw new ValidationError(`Path parameter "${name}" contains disallowed control characters`);
  }
  return encodeURIComponent(value);
}

/**
 * Validate an idempotency key against gigstack's `^[A-Za-z0-9._:-]{8,128}$` format.
 */
export function validateIdempotencyKey(key: string): string {
  if (typeof key !== "string" || !IDEMPOTENCY_KEY_REGEX.test(key)) {
    throw new ValidationError(
      `Invalid idempotencyKey: must match ${IDEMPOTENCY_KEY_REGEX.source} (8-128 chars of A-Za-z0-9._:-)`,
    );
  }
  return key;
}

/**
 * Interpolate `{param}` placeholders in a relative path template and verify the resolved URL
 * stays strictly beneath the configured base URL origin and path prefix.
 */
export function interpolatePath(
  baseUrl: string,
  template: string,
  pathParams?: Record<string, string>,
): URL {
  const interpolated = template.replace(/\{([^}]+)\}/g, (_match, paramName: string) => {
    const val = pathParams?.[paramName];
    if (val === undefined) {
      throw new ValidationError(`Missing required path parameter "${paramName}"`);
    }
    return encodePathParam(paramName, val);
  });

  const cleanRel = interpolated.startsWith("/") ? interpolated : `/${interpolated}`;
  const baseParsed = new URL(baseUrl);
  const basePath = baseParsed.pathname.replace(/\/+$/, "");
  const fullUrl = new URL(`${baseUrl}${cleanRel}`);

  if (fullUrl.origin !== baseParsed.origin) {
    throw new ValidationError("Resolved request URL escaped configured baseUrl origin");
  }
  const expectedPrefix = basePath.length > 0 ? `${basePath}/` : "/";
  if (
    fullUrl.pathname !== basePath &&
    !fullUrl.pathname.startsWith(expectedPrefix)
  ) {
    throw new ValidationError("Resolved request URL escaped configured baseUrl path prefix");
  }

  return fullUrl;
}

function isPlainObject(value: unknown): value is Record<string, unknown> {
  if (typeof value !== "object" || value === null || Array.isArray(value)) return false;
  const proto = Object.getPrototypeOf(value);
  return proto === Object.prototype || proto === null;
}

function findHeaderCaseInsensitive(
  headers: Record<string, string>,
  targetName: string,
): { key: string; value: string } | undefined {
  const lower = targetName.toLowerCase();
  for (const [key, value] of Object.entries(headers)) {
    if (key.toLowerCase() === lower) {
      return { key, value };
    }
  }
  return undefined;
}

function responseHeadersToRecord(headers: Headers): Record<string, string> {
  const record: Record<string, string> = {};
  headers.forEach((value, key) => {
    record[key.toLowerCase()] = value;
  });
  return record;
}

function isRedirectFetchError(err: unknown): boolean {
  if (!(err instanceof Error)) return false;
  const msg = `${err.message} ${err.cause instanceof Error ? err.cause.message : ""}`.toLowerCase();
  return msg.includes("redirect");
}

function buildFormUrlEncoded(body: unknown): string {
  const params = new URLSearchParams();
  if (isPlainObject(body)) {
    for (const [key, val] of Object.entries(body)) {
      if (val === undefined || val === null) continue;
      params.append(key, String(val));
    }
  } else if (typeof body === "string") {
    return body;
  }
  return params.toString();
}

export class HttpTransport {
  private readonly apiKey: string | undefined;
  readonly baseUrl: string;
  readonly timeoutMs: number;
  readonly maxRetries: number;
  readonly defaultTeam: string | undefined;
  private readonly defaultHeaders: Record<string, string>;
  private readonly fetchImpl: FetchLike;
  private readonly sleepImpl: SleepFn;
  private readonly randomImpl: () => number;

  constructor(options: GigstackOptions = {}) {
    this.apiKey = options.apiKey ?? readEnv("GIGSTACK_API_KEY");
    this.baseUrl = validateBaseUrl(
      options.baseUrl ?? readEnv("GIGSTACK_BASE_URL") ?? DEFAULT_BASE_URL,
    );

    const timeoutMs = options.timeoutMs ?? DEFAULT_TIMEOUT_MS;
    if (!Number.isFinite(timeoutMs) || timeoutMs <= 0) {
      throw new ValidationError("timeoutMs must be a positive finite number");
    }
    this.timeoutMs = timeoutMs;

    const maxRetries = options.maxRetries ?? DEFAULT_MAX_RETRIES;
    if (!Number.isInteger(maxRetries) || maxRetries < 0) {
      throw new ValidationError("maxRetries must be a non-negative integer");
    }
    this.maxRetries = maxRetries;

    this.defaultTeam = options.team ?? readEnv("GIGSTACK_TEAM");
    this.defaultHeaders = { ...(options.defaultHeaders ?? {}) };

    const resolvedFetch = options.fetch ?? (typeof globalThis.fetch === "function" ? globalThis.fetch.bind(globalThis) : undefined);
    if (!resolvedFetch) {
      throw new ConnectionError("No Fetch API implementation available; pass options.fetch");
    }
    this.fetchImpl = resolvedFetch;
    this.sleepImpl = options.sleep ?? defaultSleep;
    this.randomImpl = options.random ?? Math.random;
  }

  /** Prevent accidental API key leakage in JSON serialization. */
  toJSON(): Record<string, unknown> {
    return {
      baseUrl: this.baseUrl,
      timeoutMs: this.timeoutMs,
      maxRetries: this.maxRetries,
      defaultTeam: this.defaultTeam,
      hasApiKey: Boolean(this.apiKey),
    };
  }

  /** Prevent accidental API key leakage in Node `util.inspect`. */
  [Symbol.for("nodejs.util.inspect.custom")](): Record<string, unknown> {
    return this.toJSON();
  }

  async rawRequest<T = unknown>(req: RawRequestOptions): Promise<RawResponse<T>> {
    const auth: AuthMode = req.auth ?? "bearer";
    const method = req.method;
    const timeoutMs = req.timeoutMs ?? this.timeoutMs;
    const maxRetries = req.maxRetries ?? this.maxRetries;

    if (!Number.isFinite(timeoutMs) || timeoutMs <= 0) {
      throw new ValidationError("timeoutMs must be a positive finite number");
    }
    if (!Number.isInteger(maxRetries) || maxRetries < 0) {
      throw new ValidationError("maxRetries must be a non-negative integer");
    }

    // Build headers (defaultHeaders -> per-request headers -> Authorization & User-Agent)
    const headers: Record<string, string> = {};
    for (const [k, v] of Object.entries(this.defaultHeaders)) {
      if (k.toLowerCase() === "x-gigstack-client") continue;
      headers[k] = v;
    }
    if (req.headers) {
      for (const [k, v] of Object.entries(req.headers)) {
        headers[k] = v;
      }
    }

    // Validate Idempotency-Key (from options.idempotencyKey or explicit header)
    const existingIdemHeader = findHeaderCaseInsensitive(headers, "idempotency-key");
    let hasIdempotencyKey = false;
    if (req.idempotencyKey !== undefined) {
      validateIdempotencyKey(req.idempotencyKey);
      if (existingIdemHeader) {
        delete headers[existingIdemHeader.key];
      }
      headers["Idempotency-Key"] = req.idempotencyKey;
      hasIdempotencyKey = true;
    } else if (existingIdemHeader) {
      validateIdempotencyKey(existingIdemHeader.value);
      hasIdempotencyKey = true;
    }

    // Auth header enforcement
    const explicitAuth = findHeaderCaseInsensitive(headers, "authorization");
    if (auth === "bearer") {
      if (this.apiKey) {
        if (explicitAuth) delete headers[explicitAuth.key];
        headers["Authorization"] = `Bearer ${this.apiKey}`;
      } else if (!explicitAuth) {
        throw new AuthenticationError(
          "API key is required for authenticated gigstack API v2 endpoints. Provide apiKey or set GIGSTACK_API_KEY.",
        );
      }
    }

    // Always set canonical SDK User-Agent
    const existingUA = findHeaderCaseInsensitive(headers, "user-agent");
    if (existingUA) delete headers[existingUA.key];
    headers["User-Agent"] = USER_AGENT;

    // Resolve URL and check path traversal
    const url = interpolatePath(this.baseUrl, req.path, req.pathParams);

    // Connect team handling + conflict validation
    const queryMap: QueryParams = { ...(req.query ?? {}) };
    const effectiveTeam =
      req.team !== undefined ? req.team : auth === "bearer" ? this.defaultTeam : undefined;

    if (effectiveTeam !== undefined && effectiveTeam.length > 0) {
      const queryTeam = queryMap.team;
      if (
        queryTeam !== undefined &&
        queryTeam !== null &&
        String(queryTeam).length > 0 &&
        String(queryTeam) !== effectiveTeam
      ) {
        throw new ValidationError(
          `Conflicting team parameter: query team "${String(queryTeam)}" does not match configured/option team "${effectiveTeam}"`,
        );
      }
      if (
        isPlainObject(req.body) &&
        typeof req.body.team === "string" &&
        req.body.team.length > 0 &&
        req.body.team !== effectiveTeam
      ) {
        throw new ValidationError(
          `Conflicting team parameter: body team "${req.body.team}" does not match configured/option team "${effectiveTeam}"`,
        );
      }
      if (queryTeam === undefined || queryTeam === null || String(queryTeam).length === 0) {
        queryMap.team = effectiveTeam;
      }
    }

    // Append query parameters deterministically
    for (const [key, value] of Object.entries(queryMap)) {
      if (value === undefined || value === null) continue;
      if (Array.isArray(value)) {
        for (const item of value) {
          url.searchParams.append(key, String(item));
        }
      } else {
        url.searchParams.set(key, String(value));
      }
    }

    // Prepare request body and Content-Type
    let fetchBody: BodyInit | undefined;
    const isBodylessMethod = method === "GET" || method === "HEAD";
    if (!isBodylessMethod && req.body !== undefined) {
      if (req.contentType === "multipart/form-data") {
        // Never set manual Content-Type boundary for FormData
        const existingCt = findHeaderCaseInsensitive(headers, "content-type");
        if (existingCt) delete headers[existingCt.key];
        fetchBody =
          typeof FormData !== "undefined" && req.body instanceof FormData
            ? req.body
            : buildMultipartFormData(
                isPlainObject(req.body) ? req.body : {},
              );
      } else if (req.contentType === "application/x-www-form-urlencoded") {
        const existingCt = findHeaderCaseInsensitive(headers, "content-type");
        if (!existingCt) {
          headers["Content-Type"] = "application/x-www-form-urlencoded";
        }
        fetchBody = buildFormUrlEncoded(req.body);
      } else {
        const existingCt = findHeaderCaseInsensitive(headers, "content-type");
        if (!existingCt) {
          headers["Content-Type"] = "application/json";
        }
        fetchBody = typeof req.body === "string" ? req.body : JSON.stringify(req.body);
      }
    }

    const isReadMethod = method === "GET" || method === "HEAD";
    const canRetryWrite = !isReadMethod && req.retryWrites === true && hasIdempotencyKey;

    let attempt = 0;
    while (true) {
      attempt += 1;

      try {
        const response = await this.executeSingleAttempt(
          url.toString(),
          {
            method,
            headers,
            body: fetchBody,
            redirect: "error",
          },
          timeoutMs,
          isReadMethod,
          req.signal,
        );

        // Explicitly block 3xx redirects even if a custom fetch returns them
        if (response.status >= 300 && response.status < 400) {
          throw new ConnectionError(
            `HTTP redirect (${response.status}) blocked to prevent credential leakage`,
            { statusCode: response.status, isRedirect: true },
          );
        }

        const respHeaders = responseHeadersToRecord(response.headers);
        const parsed = await this.parseResponseBody(
          response,
          respHeaders,
          req.responseType ?? "auto",
        );

        // Non-2xx status -> throw typed error
        if (!response.ok) {
          throw parseApiError(response.status, parsed, respHeaders);
        }

        // Negative HTTP 200 guard: `{ success: false }` MUST always throw
        if (isPlainObject(parsed) && parsed.success === false) {
          throw parseApiError(response.status, parsed, respHeaders);
        }

        return {
          status: response.status,
          headers: respHeaders,
          data: parsed as T,
        };
      } catch (err) {
        const shouldRetry = this.shouldRetryError(
          err,
          attempt,
          maxRetries,
          isReadMethod,
          canRetryWrite,
        );
        if (!shouldRetry) {
          throw err;
        }
        const delayMs = this.computeRetryDelayMs(err, attempt);
        await this.sleepImpl(delayMs);
      }
    }
  }

  async request<T = unknown>(cfg: OperationRequestConfig): Promise<T> {
    const mergedQuery: QueryParams = {
      ...(cfg.query ?? {}),
      ...(cfg.options?.query ?? {}),
    };

    const raw = await this.rawRequest<unknown>({
      method: cfg.method,
      path: cfg.path,
      pathParams: cfg.pathParams,
      query: mergedQuery,
      body: cfg.body,
      contentType: cfg.contentType,
      auth: cfg.auth ?? "bearer",
      responseType: cfg.responseType,
      team: cfg.options?.team,
      idempotencyKey: cfg.options?.idempotencyKey,
      timeoutMs: cfg.options?.timeoutMs,
      maxRetries: cfg.options?.maxRetries,
      headers: cfg.options?.headers,
      signal: cfg.options?.signal,
      retryWrites: cfg.options?.retryWrites,
    });

    const unwrapMode = cfg.unwrapMode ?? "data";
    if (unwrapMode === "page") {
      return Page.fromResponse(raw.data, cfg.paginationStyle ?? "next") as unknown as T;
    }
    if (unwrapMode === "raw") {
      return raw.data as T;
    }
    // unwrapMode === "data"
    if (isPlainObject(raw.data) && "data" in raw.data) {
      return raw.data.data as T;
    }
    return raw.data as T;
  }

  private async executeSingleAttempt(
    url: string,
    init: RequestInit,
    timeoutMs: number,
    isReadMethod: boolean,
    externalSignal?: AbortSignal,
  ): Promise<Response> {
    if (externalSignal?.aborted) {
      throw new ConnectionError("Request aborted before transmission", {
        cause: externalSignal.reason,
      });
    }

    const controller = new AbortController();
    let timedOut = false;

    const onExternalAbort = (): void => {
      controller.abort(externalSignal?.reason);
    };
    if (externalSignal) {
      externalSignal.addEventListener("abort", onExternalAbort, { once: true });
    }

    const timer = setTimeout(() => {
      timedOut = true;
      controller.abort();
    }, timeoutMs);

    try {
      return await this.fetchImpl(url, {
        ...init,
        signal: controller.signal,
      });
    } catch (err) {
      if (timedOut) {
        throw new TimeoutError(`gigstack request timed out after ${timeoutMs}ms`, {
          outcome: isReadMethod ? "not_received" : "unknown",
          cause: err,
        });
      }
      if (err instanceof GigstackError) {
        throw err;
      }
      if (isRedirectFetchError(err)) {
        throw new ConnectionError("HTTP redirect blocked to prevent credential leakage", {
          isRedirect: true,
          cause: err,
        });
      }
      const message =
        err instanceof Error && err.message
          ? `Network error communicating with gigstack API: ${err.message}`
          : "Network error communicating with gigstack API";
      throw new ConnectionError(message, { cause: err });
    } finally {
      clearTimeout(timer);
      if (externalSignal) {
        externalSignal.removeEventListener("abort", onExternalAbort);
      }
    }
  }

  private async parseResponseBody(
    response: Response,
    headers: Record<string, string>,
    responseType: "auto" | "json" | "text" | "bytes",
  ): Promise<unknown> {
    if (response.status === 204 || response.status === 205) {
      return undefined;
    }

    const contentType = (headers["content-type"] ?? "").toLowerCase();

    if (responseType === "bytes") {
      const buf = await response.arrayBuffer();
      return new Uint8Array(buf);
    }

    if (responseType === "text") {
      return await response.text();
    }

    if (
      responseType === "auto" &&
      (contentType.includes("application/pdf") ||
        contentType.includes("application/zip") ||
        contentType.includes("application/octet-stream"))
    ) {
      const buf = await response.arrayBuffer();
      return new Uint8Array(buf);
    }

    const text = await response.text();
    if (text.length === 0) {
      return undefined;
    }

    const expectsJson =
      responseType === "json" ||
      contentType.includes("application/json") ||
      contentType.includes("+json") ||
      contentType === "";

    if (expectsJson) {
      try {
        return JSON.parse(text) as unknown;
      } catch (err) {
        if (response.ok && responseType === "json") {
          throw new ApiError("Failed to parse JSON response from gigstack API", {
            statusCode: response.status,
            rawBody: text,
            headers,
            cause: err,
          });
        }
        return text;
      }
    }

    // Try JSON anyway for error responses that forgot Content-Type: application/json
    if (!response.ok) {
      try {
        return JSON.parse(text) as unknown;
      } catch {
        return text;
      }
    }

    return text;
  }

  private shouldRetryError(
    err: unknown,
    attempt: number,
    maxRetries: number,
    isReadMethod: boolean,
    canRetryWrite: boolean,
  ): boolean {
    if (attempt > maxRetries) return false;

    if (err instanceof ConnectionError) {
      // Blocked redirects and aborted external signals are never retried
      if (err.isRedirect) return false;
      return isReadMethod;
    }

    if (err instanceof RateLimitError) {
      if (!err.retryable) return false;
      return isReadMethod || canRetryWrite;
    }

    if (err instanceof ApiError) {
      const status = err.statusCode;
      if (isReadMethod) {
        return status === 500 || status === 502 || status === 503 || status === 504;
      }
      if (canRetryWrite) {
        return status === 502 || status === 503 || status === 504;
      }
      return false;
    }

    return false;
  }

  private computeRetryDelayMs(err: unknown, attempt: number): number {
    if (err instanceof RateLimitError && err.retryAfter !== undefined) {
      return Math.min(MAX_BACKOFF_MS, Math.max(0, Math.round(err.retryAfter * 1000)));
    }
    const exp = BASE_BACKOFF_MS * Math.pow(2, attempt - 1);
    const jitter = Math.floor(this.randomImpl() * JITTER_MS);
    return Math.min(MAX_BACKOFF_MS, exp + jitter);
  }
}
