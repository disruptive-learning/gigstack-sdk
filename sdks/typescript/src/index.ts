/**
 * Official TypeScript and JavaScript SDK for the gigstack API v2.
 *
 * @packageDocumentation
 */

export { Gigstack, GigstackClient } from "./client.js";
export {
  DEFAULT_BASE_URL,
  DEFAULT_MAX_RETRIES,
  DEFAULT_TIMEOUT_MS,
  SDK_VERSION,
  USER_AGENT,
} from "./version.js";

export {
  HttpTransport,
  IDEMPOTENCY_KEY_REGEX,
  encodePathParam,
  interpolatePath,
  validateBaseUrl,
  validateIdempotencyKey,
  type AuthMode,
  type ContentTypeMode,
  type FetchLike,
  type GigstackOptions,
  type HttpMethod,
  type OperationRequestConfig,
  type QueryParamValue,
  type QueryParams,
  type RawRequestOptions,
  type RawResponse,
  type RequestOptions,
  type SleepFn,
  type UnwrapMode,
} from "./http.js";

export {
  ApiError,
  AuthenticationError,
  ConflictError,
  ConnectionError,
  GigstackError,
  LockedError,
  NON_TRANSIENT_RATE_LIMIT_CODES,
  NotFoundError,
  PermissionError,
  RateLimitError,
  TimeoutError,
  ValidationError,
  WebhookSignatureError,
  parseApiError,
  parseRetryAfter,
  type ConnectionErrorOptions,
  type GigstackErrorOptions,
  type RateLimitErrorOptions,
  type TimeoutErrorOptions,
  type TimeoutOutcome,
} from "./errors.js";

export {
  Page,
  createAutoPaginator,
  type AutoPaginator,
  type PageInit,
  type PaginationStyle,
} from "./pagination.js";

export {
  buildMultipartFormData,
  decodeBase64,
  encodeBase64,
  extractBinaryFile,
  isFileUpload,
  parseContentDispositionFilename,
  type BinaryFile,
  type FileUpload,
} from "./files.js";

export {
  constructEvent,
  verifyLegacySignature,
  verifySignature,
  verifyStandardSignature,
  webhooksHelper,
  type VerifyWebhookOptions,
  type WebhookEvent,
  type WebhookHeaders,
} from "./webhooks.js";

export * from "./resources/index.js";
export * from "./types/index.js";
