import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";
import { Gigstack, Page, USER_AGENT, type FetchLike, type FileUpload } from "../src/index.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SPEC_PATH = path.resolve(__dirname, "../../../spec/sdk-operations.json");

interface SpecOperation {
  operationId: string;
  resource: string;
  resource_camel: string;
  method_camel: string;
  http_method: string;
  relative_path: string;
  path_params: string[];
  query_params: string[];
  required_query_params: string[];
  header_params: string[];
  required_header_params: string[];
  has_body: boolean;
  body_required: boolean;
  body_fields: string[];
  required_body_fields: string[];
  content_type: string | null;
  response_content_types: string[];
  auth: "bearer" | "none" | "oauth2_public";
  envelope_style: string;
  unwrap_mode: "data" | "page" | "raw";
  pagination: {
    style: "next" | "cursor" | "page" | "starting_after";
    request_param: string;
    response_cursor_field: string | null;
  } | null;
  deprecated: boolean;
}

interface SpecFile {
  counts: {
    total_operations: number;
    resources: number;
    paginated: number;
    multipart: number;
    form_urlencoded: number;
    public_or_oauth2: number;
  };
  resources: Array<{ resource: string; resource_camel: string; operation_count: number }>;
  operations: SpecOperation[];
}

const spec = JSON.parse(fs.readFileSync(SPEC_PATH, "utf8")) as SpecFile;

interface CapturedRequest {
  url: string;
  method: string;
  headers: Record<string, string>;
  body: BodyInit | null | undefined;
  redirect: RequestRedirect | undefined;
}

function buildMockResponse(op: SpecOperation, pageNum = 1): Response {
  if (op.response_content_types.length === 1 && op.response_content_types[0] === "text/html") {
    return new Response("<html><body>OAuth Authorize</body></html>", {
      status: 200,
      headers: { "content-type": "text/html; charset=utf-8" },
    });
  }

  let payload: unknown;
  switch (op.envelope_style) {
    case "health":
      payload = { status: "ok", module: op.resource };
      break;
    case "raw":
      payload = { operationId: op.operationId, raw_ok: true };
      break;
    case "message_data":
      payload = { message: "ok", data: { id: `res_${op.operationId}`, ok: true } };
      break;
    case "list_next":
      payload =
        pageNum === 1
          ? {
              success: true,
              data: [{ id: `${op.operationId}_1` }],
              has_more: true,
              next: "next_tok_2",
              total_results: 2,
            }
          : {
              success: true,
              data: [{ id: `${op.operationId}_2` }],
              has_more: false,
              next: null,
              total_results: 2,
            };
      break;
    case "list_cursor":
      payload =
        pageNum === 1
          ? {
              success: true,
              data: [{ id: `${op.operationId}_1` }],
              has_more: true,
              next_cursor: "cur_tok_2",
            }
          : {
              success: true,
              data: [{ id: `${op.operationId}_2` }],
              has_more: false,
              next_cursor: null,
            };
      break;
    case "list_page":
      payload =
        pageNum === 1
          ? {
              success: true,
              data: [{ id: `${op.operationId}_1` }],
              found: 2,
              page: 1,
              per_page: 1,
            }
          : {
              success: true,
              data: [{ id: `${op.operationId}_2` }],
              found: 2,
              page: 2,
              per_page: 1,
            };
      break;
    case "list_starting_after":
      payload =
        pageNum === 1
          ? {
              success: true,
              data: [{ id: `${op.operationId}_1` }],
              has_more: true,
              next: "sa_tok_2",
            }
          : {
              success: true,
              data: [{ id: `${op.operationId}_2` }],
              has_more: false,
              next: null,
            };
      break;
    default:
      payload = {
        success: true,
        data: { id: `res_${op.operationId}`, ok: true },
        timestamp: 1767225600000,
      };
      break;
  }

  return new Response(JSON.stringify(payload), {
    status: 200,
    headers: { "content-type": "application/json" },
  });
}

function buildSyntheticArgs(op: SpecOperation): unknown[] {
  const args: unknown[] = op.path_params.map((p) => `test_${p}`);
  const nonTeamQuery = op.query_params.filter((q) => q !== "team");
  const reqOpts: Record<string, unknown> = {};

  if (op.required_header_params.includes("Idempotency-Key")) {
    reqOpts.idempotencyKey = "idem_parity_test_0123456789";
  }

  if (op.has_body) {
    const payload: Record<string, unknown> = {};

    if (op.content_type === "multipart/form-data") {
      const fields = op.required_body_fields.length > 0 ? op.required_body_fields : op.body_fields;
      const sampleFile: FileUpload = {
        filename: "sample.bin",
        content: new Uint8Array([1, 2, 3, 4]),
        contentType: "application/octet-stream",
      };
      for (const f of fields) {
        if (["file", "cert", "key", "movements_file", "commissions_file"].includes(f)) {
          payload[f] = sampleFile;
        } else {
          payload[f] = `val_${f}`;
        }
      }
    } else if (op.content_type === "application/x-www-form-urlencoded") {
      const fields = op.required_body_fields.length > 0 ? op.required_body_fields : ["grant_type"];
      for (const f of fields) {
        payload[f] = `val_${f}`;
      }
    } else {
      for (const f of op.required_body_fields) {
        payload[f] = `val_${f}`;
      }
      if (Object.keys(payload).length === 0) {
        payload.sample = true;
      }
    }

    for (const q of op.required_query_params) {
      payload[q] = q === "livemode" ? false : `q_${q}`;
    }

    args.push(payload);
    if (Object.keys(reqOpts).length > 0) {
      args.push(reqOpts);
    }
  } else if (
    op.pagination !== null ||
    nonTeamQuery.length > 0 ||
    op.required_query_params.length > 0
  ) {
    const query: Record<string, unknown> = {};
    for (const q of op.required_query_params) {
      query[q] = q === "livemode" ? false : `q_${q}`;
    }
    args.push(query);
    if (Object.keys(reqOpts).length > 0) {
      args.push(reqOpts);
    }
  } else if (Object.keys(reqOpts).length > 0) {
    args.push(reqOpts);
  }

  return args;
}

describe("378/378 Dynamic API v2 Parity Suite", () => {
  it("exposes all 30 resource namespaces declared in spec/sdk-operations.json", () => {
    const client = new Gigstack({
      apiKey: "test_api_key_parity",
      fetch: (async () => new Response("{}")) as FetchLike,
    });
    expect(spec.resources).toHaveLength(30);
    expect(spec.operations).toHaveLength(378);

    const record = client as unknown as Record<string, unknown>;
    for (const res of spec.resources) {
      expect(record[res.resource_camel], `Missing resource ${res.resource_camel}`).toBeDefined();
    }
  });

  it("executes every one of the 378 API v2 operations with exact HTTP method, path, auth, headers, content-type, and unwrapping", async () => {
    let executed = 0;

    for (const op of spec.operations) {
      let captured: CapturedRequest | undefined;

      const mockFetch: FetchLike = async (input, init) => {
        const headerObj: Record<string, string> = {};
        if (init?.headers) {
          for (const [k, v] of Object.entries(init.headers as Record<string, string>)) {
            headerObj[k.toLowerCase()] = v;
          }
        }
        captured = {
          url: String(input),
          method: init?.method ?? "GET",
          headers: headerObj,
          body: init?.body,
          redirect: init?.redirect,
        };
        return buildMockResponse(op, 1);
      };

      // Use no API key for public/OAuth2 endpoints to verify they succeed without credentials
      const client = new Gigstack({
        apiKey: op.auth === "bearer" ? "test_bearer_token_123" : undefined,
        fetch: mockFetch,
        maxRetries: 0,
      });

      const resourceObj = (client as unknown as Record<string, Record<string, unknown>>)[
        op.resource_camel
      ];
      expect(resourceObj, `Missing resource ${op.resource_camel}`).toBeDefined();

      const fn = resourceObj![op.method_camel];
      expect(
        typeof fn,
        `Missing method ${op.resource_camel}.${op.method_camel} (${op.operationId})`,
      ).toBe("function");

      const args = buildSyntheticArgs(op);
      const result = await (fn as (...a: unknown[]) => Promise<unknown>).apply(resourceObj, args);

      expect(captured, `No HTTP request issued for ${op.operationId}`).toBeDefined();

      // 1. Exact HTTP method
      expect(captured!.method, op.operationId).toBe(op.http_method);

      // 2. Exact interpolated path
      const expectedPath =
        "/v2" +
        op.relative_path.replace(/\{([^}]+)\}/g, (_m, pName: string) => `test_${pName}`);
      const parsedUrl = new URL(captured!.url);
      expect(parsedUrl.pathname, op.operationId).toBe(expectedPath);

      // 3. Required query parameters present
      for (const reqQ of op.required_query_params) {
        expect(parsedUrl.searchParams.has(reqQ), `${op.operationId} missing query ${reqQ}`).toBe(
          true,
        );
      }

      // 4. Auth header check
      if (op.auth === "bearer") {
        expect(captured!.headers["authorization"], op.operationId).toBe(
          "Bearer test_bearer_token_123",
        );
      } else {
        expect(captured!.headers["authorization"], op.operationId).toBeUndefined();
      }

      // 5. User-Agent & forbidden X-Gigstack-Client check
      expect(captured!.headers["user-agent"], op.operationId).toBe(USER_AGENT);
      expect(captured!.headers["x-gigstack-client"], op.operationId).toBeUndefined();

      // 6. Redirect blocked
      expect(captured!.redirect, op.operationId).toBe("error");

      // 7. Content-Type check
      if (op.has_body) {
        if (op.content_type === "multipart/form-data") {
          expect(captured!.body instanceof FormData, `${op.operationId} expected FormData`).toBe(
            true,
          );
          expect(
            captured!.headers["content-type"],
            `${op.operationId} must not set manual multipart boundary`,
          ).toBeUndefined();
          const synthesized = new Request(captured!.url, {
            method: captured!.method,
            body: captured!.body,
          });
          expect(synthesized.headers.get("content-type"), op.operationId).toMatch(
            /^multipart\/form-data;\s*boundary=/,
          );
        } else if (op.content_type === "application/x-www-form-urlencoded") {
          expect(captured!.headers["content-type"], op.operationId).toBe(
            "application/x-www-form-urlencoded",
          );
        } else {
          expect(captured!.headers["content-type"], op.operationId).toBe("application/json");
        }
      }

      // 8. Envelope unwrapping check
      if (op.unwrap_mode === "page") {
        expect(result instanceof Page, `${op.operationId} must return Page`).toBe(true);
        const page = result as Page<Record<string, unknown>>;
        expect(page.data).toHaveLength(1);
        expect(page.data[0]?.id).toBe(`${op.operationId}_1`);
      } else if (op.unwrap_mode === "data") {
        expect((result as Record<string, unknown>).id, op.operationId).toBe(
          `res_${op.operationId}`,
        );
      } else if (op.response_content_types[0] === "text/html") {
        expect(result, op.operationId).toContain("OAuth Authorize");
      } else if (op.envelope_style === "health") {
        expect((result as Record<string, unknown>).status, op.operationId).toBe("ok");
      } else {
        expect((result as Record<string, unknown>).raw_ok, op.operationId).toBe(true);
      }

      executed += 1;
    }

    expect(executed).toBe(378);
  });

  it("exposes and executes *AutoPaging for all 40 paginated operations across 2 pages", async () => {
    const paginatedOps = spec.operations.filter((o) => o.pagination !== null);
    expect(paginatedOps).toHaveLength(40);

    let executed = 0;
    for (const op of paginatedOps) {
      let calls = 0;
      const seenUrls: URL[] = [];

      const mockFetch: FetchLike = async (input) => {
        calls += 1;
        seenUrls.push(new URL(String(input)));
        return buildMockResponse(op, calls);
      };

      const client = new Gigstack({
        apiKey: "test_paging_key",
        fetch: mockFetch,
        maxRetries: 0,
      });

      const resourceObj = (client as unknown as Record<string, Record<string, unknown>>)[
        op.resource_camel
      ]!;
      const autoName = `${op.method_camel}AutoPaging`;
      const fn = resourceObj[autoName];
      expect(typeof fn, `Missing ${op.resource_camel}.${autoName}`).toBe("function");

      const args = buildSyntheticArgs(op);
      const paginator = (fn as (...a: unknown[]) => AsyncIterable<Record<string, unknown>>).apply(
        resourceObj,
        args,
      );

      const items: Record<string, unknown>[] = [];
      for await (const item of paginator) {
        items.push(item);
      }

      expect(calls, `${op.resource_camel}.${autoName} calls`).toBe(2);
      expect(items.map((i) => i.id), `${op.resource_camel}.${autoName} items`).toEqual([
        `${op.operationId}_1`,
        `${op.operationId}_2`,
      ]);

      // Verify second page carried the right pagination query parameter
      const secondUrl = seenUrls[1]!;
      const style = op.pagination!.style;
      if (style === "next") {
        expect(secondUrl.searchParams.get("next")).toBe("next_tok_2");
      } else if (style === "cursor") {
        expect(secondUrl.searchParams.get("cursor")).toBe("cur_tok_2");
      } else if (style === "page") {
        expect(secondUrl.searchParams.get("page")).toBe("2");
      } else if (style === "starting_after") {
        expect(secondUrl.searchParams.get("starting_after")).toBe("sa_tok_2");
      }

      executed += 1;
    }

    expect(executed).toBe(40);
  });
});
