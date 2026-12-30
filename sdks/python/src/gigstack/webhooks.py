from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
from collections.abc import Mapping
from typing import Any

from ._errors import WebhookSignatureError

DEFAULT_TOLERANCE_SECONDS = 300


def _get_header_ci(headers: Mapping[str, str], name: str) -> str | None:
    target = name.lower()
    for key, value in headers.items():
        if key.lower() == target:
            return value
    return None


def _to_bytes(payload: bytes | bytearray | str) -> bytes:
    if isinstance(payload, bytes):
        return payload
    if isinstance(payload, bytearray):
        return bytes(payload)
    if isinstance(payload, str):
        return payload.encode("utf-8")
    raise WebhookSignatureError("Webhook payload must be bytes or str.")


def verify_standard_signature(
    payload: bytes | bytearray | str,
    headers: Mapping[str, str],
    secret: str,
    *,
    tolerance: int = DEFAULT_TOLERANCE_SECONDS,
    now: int | float | None = None,
) -> bool:
    """Verify gigstack standard (Scheme A / Svix-style) webhook signatures.

    CRITICAL: The HMAC-SHA256 key is the COMPLETE UTF-8 signing secret including
    the `whsec_` prefix. Do NOT strip `whsec_` or base64-decode it.
    """
    if not secret:
        raise WebhookSignatureError("Webhook signing secret is required.")

    webhook_id = _get_header_ci(headers, "Webhook-Id")
    timestamp_str = _get_header_ci(headers, "Webhook-Timestamp")
    signature_header = _get_header_ci(headers, "Webhook-Signature")

    if not webhook_id or not timestamp_str or not signature_header:
        raise WebhookSignatureError(
            "Missing required standard webhook headers (Webhook-Id, Webhook-Timestamp, Webhook-Signature)."
        )

    try:
        timestamp_int = int(timestamp_str.strip())
    except ValueError as exc:
        raise WebhookSignatureError("Invalid Webhook-Timestamp header.") from exc

    if tolerance > 0:
        current_time = time.time() if now is None else float(now)
        if abs(current_time - timestamp_int) > tolerance:
            raise WebhookSignatureError(
                f"Webhook timestamp {timestamp_int} is outside the {tolerance}s tolerance window."
            )

    raw_body = _to_bytes(payload)
    signed_content = f"{webhook_id.strip()}.{timestamp_str.strip()}.".encode() + raw_body
    digest = hmac.new(secret.encode("utf-8"), signed_content, hashlib.sha256).digest()
    expected = base64.b64encode(digest).decode("ascii")

    for token in signature_header.strip().split():
        if token.startswith("v1,"):
            candidate = token[3:]
            if hmac.compare_digest(candidate, expected):
                return True

    raise WebhookSignatureError("Webhook signature did not match expected HMAC-SHA256 digest.")


def verify_legacy_signature(
    payload: bytes | bytearray | str,
    headers: Mapping[str, str],
    secret: str,
) -> bool:
    """Verify gigstack legacy (Scheme B / X-Gigstack-Signature) webhook signatures."""
    if not secret:
        raise WebhookSignatureError("Webhook signing secret is required.")

    signature_header = _get_header_ci(headers, "X-Gigstack-Signature")
    if not signature_header:
        raise WebhookSignatureError("Missing X-Gigstack-Signature header.")

    raw_body = _to_bytes(payload)
    expected = "sha256=" + hmac.new(secret.encode("utf-8"), raw_body, hashlib.sha256).hexdigest()

    if hmac.compare_digest(signature_header.strip().lower(), expected):
        return True

    raise WebhookSignatureError("Legacy webhook signature did not match expected HMAC-SHA256 digest.")


def verify_signature(
    payload: bytes | bytearray | str,
    headers: Mapping[str, str],
    secret: str,
    *,
    tolerance: int = DEFAULT_TOLERANCE_SECONDS,
    now: int | float | None = None,
) -> bool:
    """Verify a gigstack webhook signature, auto-detecting Scheme A then Scheme B."""
    has_standard = any(
        _get_header_ci(headers, name) is not None
        for name in ("Webhook-Id", "Webhook-Timestamp", "Webhook-Signature")
    )
    if has_standard:
        return verify_standard_signature(
            payload,
            headers,
            secret,
            tolerance=tolerance,
            now=now,
        )

    if _get_header_ci(headers, "X-Gigstack-Signature") is not None:
        return verify_legacy_signature(payload, headers, secret)

    raise WebhookSignatureError("Missing gigstack webhook signature headers.")


def construct_event(
    payload: bytes | bytearray | str,
    headers: Mapping[str, str],
    secret: str,
    *,
    tolerance: int = DEFAULT_TOLERANCE_SECONDS,
    now: int | float | None = None,
) -> dict[str, Any]:
    """Verify a gigstack webhook signature and parse its JSON payload into an event dict."""
    verify_signature(payload, headers, secret, tolerance=tolerance, now=now)
    raw_body = _to_bytes(payload)
    try:
        parsed = json.loads(raw_body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise WebhookSignatureError(f"Invalid JSON webhook payload: {exc}") from exc
    if not isinstance(parsed, dict):
        raise WebhookSignatureError("Expected webhook payload to decode to a JSON object.")
    return parsed
