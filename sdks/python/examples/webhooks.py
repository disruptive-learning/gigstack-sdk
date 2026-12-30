"""Webhook signature verification example (Scheme A and Scheme B)."""

from __future__ import annotations

from gigstack import WebhookSignatureError, construct_event


def main() -> None:
    secret = "whsec_test_gigstack_signing_secret_0123456789"
    payload = (
        '{"id":"log_1--wh_1","type":"invoice.created","created":1767225600000,'
        '"livemode":false,"data":{"object":{"id":"inv_123"}}}'
    )
    headers = {
        "Webhook-Id": "msg_01J9GIGSTACKTEST",
        "Webhook-Timestamp": "1767225600",
        "Webhook-Signature": "v1,bchCl+YfrnFlzYFAeCqBk02CT1unPvAYoteanzGOmes=",
    }

    try:
        event = construct_event(payload, headers, secret, now=1767225720)
        print("Verified event:", event["type"], event["data"]["object"]["id"])
    except WebhookSignatureError as exc:
        print("Verification failed:", exc.message)


if __name__ == "__main__":
    main()
