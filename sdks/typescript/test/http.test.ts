import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { afterEach, describe, expect, it } from "vitest";
import {
  ApiError,
  AuthenticationError,
  ConnectionError,
  Gigstack,
  RateLimitError,
  TimeoutError,
  USER_AGENT,
  ValidationError,
  encodePathParam,
  validateBaseUrl,
  validateIdempotencyKey,
  type FetchLike,
} from "../src/index.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const VECTORS = JSON.parse(
  fs.readFileSync(path.resolve(__dirname, "../../../spec/test-vectors.json"), "utf8"),
) as {
  security: {
    invalid_path_params: string[];
    invalid_base_urls: string[];
    valid_base_urls: string[];
    invalid_idempotency_keys: string[];
    valid_idempotency_keys: string[];
  };
};

describe("HTTP transport, security, auth & safe retries", () => {
  const originalEnv = { ...process.env };

  afterEach(() => {
    process.env = { ...originalEnv };
  });

  describe("baseUrl validation", () => {
    it("accepts all valid HTTPS and localhost HTTP base URLs and strips trailing slashes", () => {
      for (const u of VECTORS.security.valid_base_urls) {
        expect(validateBaseUrl(`${u}/`)).toBe(u);
      }
    });

    it("rejects all invalid base URLs from shared security vectors", () => {
      for (const u of VECTORS.security.invalid_base_urls) {
        expect(() => validateBaseUrl(u), `Expected rejection for ${u}`).toThrow(ValidationError);
      }
    });
  });

  describe("path parameter traversal guard & encoding", () => {
    it("rejects all invalid path params from shared security vectors", () => {
      for (const bad of VECTORS.security.invalid_path_params) {
        expect(() => encodePathParam("id", bad), `Expected rejection for ${JSON.stringify(bad)}`).toThrow(
          ValidationError,
        );
      }
    });

    it("URL-encodes safe special characters in path parameters", async () => {
      let capturedUrl = "";
      const client = new Gigstack({
        apiKey: "test_key",
        fetch: (async (url) => {
          capturedUrl = String(url);
          return new Response(JSON.stringify({ data: { id: "cli 1+2" } }), {
            status: 200,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      await client.clients.retrieve("cli 1+2");
      expect(new URL(capturedUrl).pathname).toBe("/v2/clients/cli%201%2B2");
    });
  });

  describe("idempotencyKey validation", () => {
    it("accepts valid idempotency keys and rejects invalid ones", () => {
      for (const k of VECTORS.security.valid_idempotency_keys) {
        expect(validateIdempotencyKey(k)).toBe(k);
      }
      for (const bad of VECTORS.security.invalid_idempotency_keys) {
        expect(() => validateIdempotencyKey(bad)).toThrow(ValidationError);
      }
    });
  });

  describe("auth, env fallbacks & secret hygiene", () => {
    it("reads GIGSTACK_API_KEY, GIGSTACK_BASE_URL, and GIGSTACK_TEAM from env", async () => {
      process.env.GIGSTACK_API_KEY = "env_secret_key_xyz";
      process.env.GIGSTACK_BASE_URL = "http://127.0.0.1:9999/v2";
      process.env.GIGSTACK_TEAM = "team_env_1";

      let capturedUrl = "";
      let capturedAuth = "";
      const client = new Gigstack({
        fetch: (async (url, init) => {
          capturedUrl = String(url);
          capturedAuth = (init?.headers as Record<string, string>)["Authorization"] ?? "";
          return new Response(JSON.stringify({ data: { id: "cli_1" } }), {
            status: 200,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      await client.clients.retrieve("cli_1");
      expect(capturedUrl).toBe("http://127.0.0.1:9999/v2/clients/cli_1?team=team_env_1");
      expect(capturedAuth).toBe("Bearer env_secret_key_xyz");

      // Never leak apiKey in JSON serialization or inspect output
      expect(JSON.stringify(client)).not.toContain("env_secret_key_xyz");
    });

    it("throws AuthenticationError client-side when calling bearer endpoint without apiKey", async () => {
      delete process.env.GIGSTACK_API_KEY;
      let called = false;
      const client = new Gigstack({
        fetch: (async () => {
          called = true;
          return new Response("{}");
        }) as FetchLike,
      });

      await expect(client.clients.retrieve("cli_1")).rejects.toThrow(AuthenticationError);
      expect(called).toBe(false);
    });

    it("allows public and OAuth2 calls without an apiKey", async () => {
      delete process.env.GIGSTACK_API_KEY;
      const client = new Gigstack({
        fetch: (async () =>
          new Response(JSON.stringify({ status: "ok", module: "auth" }), {
            status: 200,
            headers: { "content-type": "application/json" },
          })) as FetchLike,
      });

      const res = await client.auth.health();
      expect(res.status).toBe("ok");
    });

    it("strips X-Gigstack-Client from defaultHeaders and always sends SDK User-Agent", async () => {
      let headers: Record<string, string> = {};
      const client = new Gigstack({
        apiKey: "test_key",
        defaultHeaders: { "X-Gigstack-Client": "mcp", "X-Custom": "1" },
        fetch: (async (_u, init) => {
          headers = (init?.headers as Record<string, string>) ?? {};
          return new Response(JSON.stringify({ data: {} }), {
            status: 200,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      await client.clients.retrieve("cli_1");
      expect(headers["User-Agent"]).toBe(USER_AGENT);
      expect(headers["X-Custom"]).toBe("1");
      expect(headers["X-Gigstack-Client"]).toBeUndefined();
    });
  });

  describe("Connect team conflict validation", () => {
    it("throws ValidationError when query team conflicts with configured/option team", async () => {
      let called = false;
      const client = new Gigstack({
        apiKey: "test_key",
        team: "team_a",
        fetch: (async () => {
          called = true;
          return new Response("{}");
        }) as FetchLike,
      });

      await expect(client.clients.list({ team: "team_b" })).rejects.toThrow(ValidationError);
      expect(called).toBe(false);
    });

    it("throws ValidationError when body team conflicts with option team", async () => {
      const client = new Gigstack({
        apiKey: "test_key",
        fetch: (async () => new Response("{}")) as FetchLike,
      });

      await expect(
        client.rawRequest({
          method: "POST",
          path: "/clients",
          body: { name: "ACME", team: "team_b" },
          team: "team_a",
        }),
      ).rejects.toThrow(ValidationError);
    });

    it("allows per-request options.team to override client default team", async () => {
      let capturedUrl = "";
      const client = new Gigstack({
        apiKey: "test_key",
        team: "team_a",
        fetch: (async (url) => {
          capturedUrl = String(url);
          return new Response(JSON.stringify({ data: { id: "cli_1" } }), {
            status: 200,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      await client.clients.retrieve("cli_1", { team: "team_override" });
      expect(new URL(capturedUrl).searchParams.get("team")).toBe("team_override");
    });
  });

  describe("redirects, empty 2xx & rawRequest", () => {
    it("blocks 3xx redirects and converts them to non-retryable ConnectionError", async () => {
      let calls = 0;
      const client = new Gigstack({
        apiKey: "test_key",
        maxRetries: 2,
        sleep: async () => {},
        fetch: (async () => {
          calls += 1;
          return new Response(null, {
            status: 302,
            headers: { location: "https://evil.example.com" },
          });
        }) as FetchLike,
      });

      await expect(client.clients.retrieve("cli_1")).rejects.toThrow(ConnectionError);
      expect(calls).toBe(1);
    });

    it("converts fetch redirect TypeError to non-retryable ConnectionError", async () => {
      let calls = 0;
      const client = new Gigstack({
        apiKey: "test_key",
        maxRetries: 2,
        sleep: async () => {},
        fetch: (async () => {
          calls += 1;
          throw new TypeError("fetch failed: unexpected redirect");
        }) as FetchLike,
      });

      await expect(client.clients.retrieve("cli_1")).rejects.toThrow(ConnectionError);
      expect(calls).toBe(1);
    });

    it("tolerates 204 No Content and empty 200 bodies without JSON parse errors", async () => {
      const client = new Gigstack({
        apiKey: "test_key",
        fetch: (async (url) => {
          if (String(url).includes("revoke")) {
            return new Response(null, { status: 204 });
          }
          return new Response("", { status: 200 });
        }) as FetchLike,
      });

      expect(await client.oauth2.revoke({ token: "tok" })).toBeUndefined();
      expect(await client.clients.delete("cli_1")).toBeUndefined();
    });

    it("exposes full un-unwrapped envelope & headers via client.rawRequest", async () => {
      const client = new Gigstack({
        apiKey: "test_key",
        fetch: (async () =>
          new Response(
            JSON.stringify({
              success: true,
              data: { id: "wh_1" },
              operation: { id: "op_1", status: "confirmed" },
            }),
            {
              status: 201,
              headers: { "content-type": "application/json", "x-request-id": "req_abc" },
            },
          )) as FetchLike,
      });

      const res = await client.rawRequest<{
        data: { id: string };
        operation: { id: string; status: string };
      }>({
        method: "POST",
        path: "/webhooks",
        body: { url: "https://example.com/hook", events: ["invoice.created"] },
      });

      expect(res.status).toBe(201);
      expect(res.headers["x-request-id"]).toBe("req_abc");
      expect(res.data.data.id).toBe("wh_1");
      expect(res.data.operation.status).toBe("confirmed");
    });
  });

  describe("safe retries with injectable sleep (zero real delays)", () => {
    it("retries GET on 503 and transient 429 honoring Retry-After and exponential backoff", async () => {
      const sleeps: number[] = [];
      let calls = 0;
      const client = new Gigstack({
        apiKey: "test_key",
        maxRetries: 2,
        sleep: async (ms) => {
          sleeps.push(ms);
        },
        random: () => 0.5, // jitter = 125ms
        fetch: (async () => {
          calls += 1;
          if (calls === 1) {
            return new Response(JSON.stringify({ error: { code: "rate_limit_exceeded", message: "Slow down" } }), {
              status: 429,
              headers: { "content-type": "application/json", "retry-after": "3" },
            });
          }
          if (calls === 2) {
            return new Response(JSON.stringify({ error: { code: "service_unavailable", message: "Try again" } }), {
              status: 503,
              headers: { "content-type": "application/json" },
            });
          }
          return new Response(JSON.stringify({ data: { id: "cli_ok" } }), {
            status: 200,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      const res = await client.clients.retrieve("cli_ok");
      expect(res.id).toBe("cli_ok");
      expect(calls).toBe(3);
      expect(sleeps).toEqual([3000, 1125]);
    });

    it("does NOT retry non-transient 429 quota codes (credit_limit, test_stamp_limit, daily_limit_exceeded)", async () => {
      for (const code of ["credit_limit", "test_stamp_limit", "daily_limit_exceeded"]) {
        let calls = 0;
        const sleeps: number[] = [];
        const client = new Gigstack({
          apiKey: "test_key",
          maxRetries: 2,
          sleep: async (ms) => {
            sleeps.push(ms);
          },
          fetch: (async () => {
            calls += 1;
            return new Response(
              JSON.stringify({ success: false, error: { code, message: "Quota hit" } }),
              { status: 429, headers: { "content-type": "application/json" } },
            );
          }) as FetchLike,
        });

        await expect(client.clients.retrieve("cli_1")).rejects.toThrow(RateLimitError);
        expect(calls).toBe(1);
        expect(sleeps).toEqual([]);
      }
    });

    it("NEVER auto-retries writes by default even on 503", async () => {
      let calls = 0;
      const client = new Gigstack({
        apiKey: "test_key",
        maxRetries: 2,
        sleep: async () => {},
        fetch: (async () => {
          calls += 1;
          return new Response(JSON.stringify({ error: { message: "Unavailable" } }), {
            status: 503,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      await expect(client.clients.create({ name: "ACME" })).rejects.toThrow(ApiError);
      expect(calls).toBe(1);
    });

    it("retries writes ONLY when BOTH retryWrites=true AND idempotencyKey are provided", async () => {
      let callsWithoutKey = 0;
      const client = new Gigstack({
        apiKey: "test_key",
        maxRetries: 2,
        sleep: async () => {},
        fetch: (async () => {
          callsWithoutKey += 1;
          return new Response(JSON.stringify({ error: { message: "Bad Gateway" } }), {
            status: 502,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      // retryWrites without idempotencyKey -> still must NOT retry
      await expect(
        client.clients.create({ name: "ACME" }, { retryWrites: true }),
      ).rejects.toThrow(ApiError);
      expect(callsWithoutKey).toBe(1);

      // retryWrites WITH idempotencyKey -> retries 502 and succeeds
      let callsWithKey = 0;
      const client2 = new Gigstack({
        apiKey: "test_key",
        maxRetries: 2,
        sleep: async () => {},
        fetch: (async () => {
          callsWithKey += 1;
          if (callsWithKey === 1) {
            return new Response(JSON.stringify({ error: { message: "Bad Gateway" } }), {
              status: 502,
              headers: { "content-type": "application/json" },
            });
          }
          return new Response(JSON.stringify({ data: { id: "cli_retried" } }), {
            status: 200,
            headers: { "content-type": "application/json" },
          });
        }) as FetchLike,
      });

      const created = await client2.clients.create(
        { name: "ACME" },
        { retryWrites: true, idempotencyKey: "idem_write_retry_01" },
      );
      expect(created.id).toBe("cli_retried");
      expect(callsWithKey).toBe(2);
    });

    it("throws TimeoutError with outcome when request times out", async () => {
      const client = new Gigstack({
        apiKey: "test_key",
        timeoutMs: 15,
        maxRetries: 0,
        fetch: (async (_u, init) =>
          new Promise<Response>((_resolve, reject) => {
            init?.signal?.addEventListener("abort", () => {
              reject(new DOMException("Aborted", "AbortError"));
            });
          })) as FetchLike,
      });

      try {
        await client.clients.create({ name: "Slow" });
        expect.fail("Expected TimeoutError");
      } catch (err) {
        expect(err).toBeInstanceOf(TimeoutError);
        expect((err as TimeoutError).outcome).toBe("unknown");
      }
    });
  });
});
