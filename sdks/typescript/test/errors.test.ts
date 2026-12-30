import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";
import {
  ApiError,
  AuthenticationError,
  ConflictError,
  ConnectionError,
  Gigstack,
  GigstackError,
  LockedError,
  NotFoundError,
  PermissionError,
  RateLimitError,
  TimeoutError,
  ValidationError,
  WebhookSignatureError,
  parseApiError,
  parseRetryAfter,
  type FetchLike,
} from "../src/index.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const VECTORS = JSON.parse(
  fs.readFileSync(path.resolve(__dirname, "../../../spec/test-vectors.json"), "utf8"),
) as {
  error_shapes: Array<{
    name: string;
    status: number;
    body: unknown;
    expected_class: string;
    expected_code: string | null;
    expected_message_contains?: string;
    expected_retryable?: boolean;
  }>;
};

const CLASS_MAP: Record<string, new (...args: never[]) => GigstackError> = {
  AuthenticationError,
  PermissionError,
  NotFoundError,
  ValidationError,
  ConflictError,
  LockedError,
  RateLimitError,
  ApiError,
  TimeoutError,
  ConnectionError,
  WebhookSignatureError,
};

describe("Typed error hierarchy & 5-shape API v2 error parser", () => {
  it("normalizes every shared test vector in spec/test-vectors.json", () => {
    expect(VECTORS.error_shapes.length).toBeGreaterThanOrEqual(8);

    for (const vec of VECTORS.error_shapes) {
      const err = parseApiError(vec.status, vec.body, { "x-request-id": "req_vec_1" });
      const ExpectedClass = CLASS_MAP[vec.expected_class];
      expect(ExpectedClass, `Unknown expected class ${vec.expected_class}`).toBeDefined();
      expect(err, vec.name).toBeInstanceOf(GigstackError);
      expect(err, vec.name).toBeInstanceOf(ExpectedClass!);
      expect(err.statusCode, vec.name).toBe(vec.status);
      expect(err.code, vec.name).toBe(vec.expected_code);
      expect(err.requestId, vec.name).toBe("req_vec_1");
      expect(err.rawBody, vec.name).toEqual(vec.body);
      if (vec.expected_message_contains) {
        expect(err.message, vec.name).toContain(vec.expected_message_contains);
      }
      if (vec.expected_retryable !== undefined) {
        expect((err as RateLimitError).retryable, vec.name).toBe(vec.expected_retryable);
      }
    }
  });

  it("handles HTTP 200 with { success: false } by throwing ApiError instead of unwrapping stale data", async () => {
    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async () =>
        new Response(
          JSON.stringify({
            success: false,
            error: { code: "operation_unconfirmed", message: "Operation did not confirm" },
            data: { id: "stale_receipt" },
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        )) as FetchLike,
    });

    await expect(client.clients.retrieve("cli_1")).rejects.toMatchObject({
      name: "ApiError",
      statusCode: 200,
      code: "operation_unconfirmed",
      message: "Operation did not confirm",
    });
  });

  it("handles legacy string-array message, GCP gateway numeric code, simple string error, and HTML fallback", () => {
    // Shape 3b: { message: ["field x is required"] }
    const arrErr = parseApiError(400, { message: ["field x is required", "zip invalid"] });
    expect(arrErr).toBeInstanceOf(ValidationError);
    expect(arrErr.message).toContain("field x is required");
    expect(arrErr.details).toEqual(["field x is required", "zip invalid"]);

    // Shape 2b: GCP Gateway { code: 401, message: "Jwt is missing" }
    const gwErr = parseApiError(401, { code: 401, message: "Jwt is missing" });
    expect(gwErr).toBeInstanceOf(AuthenticationError);
    expect(gwErr.message).toBe("Jwt is missing");

    // Shape 5a: { error: "Files not found" }
    const notFound = parseApiError(404, { error: "Files not found" });
    expect(notFound).toBeInstanceOf(NotFoundError);
    expect(notFound.message).toBe("Files not found");

    // 403 PermissionError
    const perm = parseApiError(403, { message: "API Key inválida." });
    expect(perm).toBeInstanceOf(PermissionError);
    expect(perm.message).toBe("API Key inválida.");

    // Non-JSON HTML proxy fallback
    const htmlErr = parseApiError(502, "<html><body>502 Bad Gateway</body></html>");
    expect(htmlErr).toBeInstanceOf(ApiError);
    expect(htmlErr.message).toContain("502 Bad Gateway");
  });

  it("parses Retry-After as delta-seconds and HTTP-date", () => {
    expect(parseRetryAfter("12")).toBe(12);
    expect(parseRetryAfter("0")).toBe(0);
    const futureDate = new Date(1_767_225_610_000).toUTCString();
    expect(parseRetryAfter(futureDate, 1_767_225_600_000)).toBe(10);
    expect(parseRetryAfter("not-a-date")).toBeUndefined();
  });
});
