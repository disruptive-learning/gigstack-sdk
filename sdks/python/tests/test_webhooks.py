from __future__ import annotations

import json
from pathlib import Path

import pytest

from gigstack import (
    WebhookSignatureError,
    construct_event,
    verify_legacy_signature,
    verify_signature,
    verify_standard_signature,
)

VECTORS = json.loads(
    (Path(__file__).resolve().parents[3] / "spec" / "test-vectors.json").read_text(encoding="utf-8")
)
SCHEME_A = VECTORS["webhooks"]["scheme_a_standard"]
SCHEME_B = VECTORS["webhooks"]["scheme_b_legacy"]


def test_scheme_a_standard_signature_valid_and_rotated() -> None:
    assert verify_standard_signature(
        SCHEME_A["payload"],
        SCHEME_A["headers"],
        SCHEME_A["secret"],
        tolerance=SCHEME_A["tolerance_seconds"],
        now=SCHEME_A["valid_now"],
    )

    # Case-insensitive headers + bytes payload + rotated multi-signature header
    rotated_headers = {
        "webhook-id": SCHEME_A["webhook_id"],
        "webhook-timestamp": SCHEME_A["timestamp"],
        "webhook-signature": SCHEME_A["rotated_signature_header"],
    }
    assert verify_signature(
        SCHEME_A["payload"].encode("utf-8"),
        rotated_headers,
        SCHEME_A["secret"],
        tolerance=SCHEME_A["tolerance_seconds"],
        now=SCHEME_A["valid_now"],
    )
    assert verify_signature(
        SCHEME_A["payload"],
        rotated_headers,
        SCHEME_A["rotated_secret"],
        tolerance=SCHEME_A["tolerance_seconds"],
        now=SCHEME_A["valid_now"],
    )


def test_scheme_a_replay_tolerance_and_invalid_signature() -> None:
    with pytest.raises(WebhookSignatureError):
        verify_standard_signature(
            SCHEME_A["payload"],
            SCHEME_A["headers"],
            SCHEME_A["secret"],
            tolerance=SCHEME_A["tolerance_seconds"],
            now=SCHEME_A["expired_now"],
        )

    # tolerance=0 disables replay check
    assert verify_standard_signature(
        SCHEME_A["payload"],
        SCHEME_A["headers"],
        SCHEME_A["secret"],
        tolerance=0,
        now=SCHEME_A["expired_now"],
    )

    bad_headers = dict(SCHEME_A["headers"])
    bad_headers["Webhook-Signature"] = SCHEME_A["invalid_signature"]
    with pytest.raises(WebhookSignatureError):
        verify_standard_signature(
            SCHEME_A["payload"],
            bad_headers,
            SCHEME_A["secret"],
            now=SCHEME_A["valid_now"],
        )


def test_scheme_b_legacy_signature_and_construct_event() -> None:
    assert verify_legacy_signature(
        SCHEME_B["payload"],
        SCHEME_B["headers"],
        SCHEME_B["secret"],
    )

    # Auto-detect Scheme B via verify_signature + construct_event
    event = construct_event(
        SCHEME_B["payload"].encode("utf-8"),
        {"x-gigstack-signature": SCHEME_B["expected_signature"]},
        SCHEME_B["secret"],
    )
    assert event["event"] == "sat.invoice.synced"
    assert event["data"]["uuid"] == "12345678-1234-1234-1234-1234567890ab"

    # Scheme A construct_event
    std_event = construct_event(
        SCHEME_A["payload"],
        SCHEME_A["headers"],
        SCHEME_A["secret"],
        now=SCHEME_A["valid_now"],
    )
    assert std_event["type"] == "invoice.created"
    assert std_event["data"]["object"]["id"] == "inv_123"

    # Invalid legacy signature
    with pytest.raises(WebhookSignatureError):
        verify_legacy_signature(
            SCHEME_B["payload"],
            {"X-Gigstack-Signature": SCHEME_B["invalid_signature"]},
            SCHEME_B["secret"],
        )

    # Missing headers
    with pytest.raises(WebhookSignatureError):
        verify_signature(SCHEME_A["payload"], {}, SCHEME_A["secret"])
