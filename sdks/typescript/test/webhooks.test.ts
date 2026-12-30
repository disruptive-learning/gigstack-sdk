import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";
import {
  Gigstack,
  WebhookSignatureError,
  constructEvent,
  verifyLegacySignature,
  verifySignature,
  verifyStandardSignature,
} from "../src/index.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const VECTORS = JSON.parse(
  fs.readFileSync(path.resolve(__dirname, "../../../spec/test-vectors.json"), "utf8"),
) as {
  webhooks: {
    scheme_a_standard: {
      secret: string;
      rotated_secret: string;
      webhook_id: string;
      timestamp: string;
      timestamp_int: number;
      payload: string;
      expected_signature: string;
      rotated_signature_header: string;
      headers: Record<string, string>;
      invalid_signature: string;
      expired_now: number;
      valid_now: number;
      tolerance_seconds: number;
    };
    scheme_b_legacy: {
      secret: string;
      payload: string;
      expected_signature: string;
      headers: Record<string, string>;
      invalid_signature: string;
    };
  };
};

const vecA = VECTORS.webhooks.scheme_a_standard;
const vecB = VECTORS.webhooks.scheme_b_legacy;

describe("Webhook signature verification (Scheme A + Scheme B test vectors)", () => {
  it("verifies Scheme A standard signature using the COMPLETE whsec_ UTF-8 secret", () => {
    expect(
      verifyStandardSignature(vecA.payload, vecA.headers, vecA.secret, {
        now: vecA.valid_now,
        toleranceSeconds: vecA.tolerance_seconds,
      }),
    ).toBe(true);

    // Works with Uint8Array raw body and Web Headers instance (case-insensitive)
    const rawBytes = new TextEncoder().encode(vecA.payload);
    const webHeaders = new Headers({
      "webhook-id": vecA.webhook_id,
      "webhook-timestamp": vecA.timestamp,
      "webhook-signature": vecA.expected_signature,
    });
    expect(
      verifySignature(rawBytes, webHeaders, vecA.secret, {
        now: vecA.valid_now,
        toleranceSeconds: vecA.tolerance_seconds,
      }),
    ).toBe(true);
  });

  it("verifies rotated space-separated Webhook-Signature header with both current and rotated secrets", () => {
    const rotatedHeaders = {
      "Webhook-Id": vecA.webhook_id,
      "Webhook-Timestamp": vecA.timestamp,
      "Webhook-Signature": vecA.rotated_signature_header,
    };

    expect(
      verifyStandardSignature(vecA.payload, rotatedHeaders, vecA.secret, {
        now: vecA.valid_now,
      }),
    ).toBe(true);
    expect(
      verifyStandardSignature(vecA.payload, rotatedHeaders, vecA.rotated_secret, {
        now: vecA.valid_now,
      }),
    ).toBe(true);
  });

  it("rejects Scheme A replay outside tolerance, but allows toleranceSeconds: 0", () => {
    expect(() =>
      verifyStandardSignature(vecA.payload, vecA.headers, vecA.secret, {
        now: vecA.expired_now,
        toleranceSeconds: vecA.tolerance_seconds,
      }),
    ).toThrow(WebhookSignatureError);

    expect(
      verifyStandardSignature(vecA.payload, vecA.headers, vecA.secret, {
        now: vecA.expired_now,
        toleranceSeconds: 0,
      }),
    ).toBe(true);
  });

  it("rejects invalid Scheme A signature and missing headers", () => {
    expect(() =>
      verifyStandardSignature(
        vecA.payload,
        {
          ...vecA.headers,
          "Webhook-Signature": vecA.invalid_signature,
        },
        vecA.secret,
        { now: vecA.valid_now },
      ),
    ).toThrow(WebhookSignatureError);

    expect(() => verifySignature(vecA.payload, {}, vecA.secret)).toThrow(WebhookSignatureError);
  });

  it("verifies Scheme B legacy X-Gigstack-Signature and rejects invalid signatures", () => {
    expect(verifyLegacySignature(vecB.payload, vecB.headers, vecB.secret)).toBe(true);
    expect(verifySignature(vecB.payload, vecB.headers, vecB.secret)).toBe(true);

    expect(() =>
      verifyLegacySignature(
        vecB.payload,
        { "x-gigstack-signature": vecB.invalid_signature },
        vecB.secret,
      ),
    ).toThrow(WebhookSignatureError);
  });

  it("constructEvent verifies signature and parses typed JSON via top-level, static, and instance APIs", () => {
    const evtA = constructEvent(vecA.payload, vecA.headers, vecA.secret, {
      now: vecA.valid_now,
    });
    expect(evtA.id).toBe("log_1--wh_1");
    expect(evtA.type).toBe("invoice.created");

    const evtB = Gigstack.webhooks.constructEvent(vecB.payload, vecB.headers, vecB.secret);
    expect(evtB.event).toBe("sat.invoice.synced");

    const client = new Gigstack({ apiKey: "test_key" });
    const evtInstance = client.webhooks.constructEvent(vecA.payload, vecA.headers, vecA.secret, {
      now: vecA.valid_now,
    });
    expect(evtInstance.type).toBe("invoice.created");
  });
});
