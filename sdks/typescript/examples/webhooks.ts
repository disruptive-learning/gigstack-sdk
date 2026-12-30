/**
 * Webhook signature verification for both Scheme A (whsec_) and Scheme B (legacy sha256).
 *
 * Run with:
 *   npx tsx examples/webhooks.ts
 */

import { constructEvent, verifyLegacySignature } from "../src/index.js";

const standardSecret = "whsec_test_gigstack_signing_secret_0123456789";
const standardPayload =
  '{"id":"log_1--wh_1","type":"invoice.created","created":1767225600000,"livemode":false,"data":{"object":{"id":"inv_123"}}}';
const standardHeaders = {
  "Webhook-Id": "msg_01J9GIGSTACKTEST",
  "Webhook-Timestamp": "1767225600",
  "Webhook-Signature": "v1,bchCl+YfrnFlzYFAeCqBk02CT1unPvAYoteanzGOmes=",
};

const event = constructEvent(standardPayload, standardHeaders, standardSecret, {
  now: 1767225720,
  toleranceSeconds: 300,
});
console.log("Verified Scheme A event:", event.type, event.id);

const legacySecret = "legacy_webhook_secret_0123456789";
const legacyPayload =
  '{"id":"evt_0123456789abcdef","event":"sat.invoice.synced","created_at":1767225600,"data":{"uuid":"12345678-1234-1234-1234-1234567890ab"}}';
const legacyHeaders = {
  "X-Gigstack-Signature":
    "sha256=6f020f15594fa2f3f644d9f2e4f09ac09d75f4ab8ef9a3cffe2b813b8fd421fa",
};

verifyLegacySignature(legacyPayload, legacyHeaders, legacySecret);
console.log("Verified Scheme B legacy webhook signature!");
