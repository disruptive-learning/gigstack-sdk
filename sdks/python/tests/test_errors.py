from __future__ import annotations

import json
from pathlib import Path

import pytest

from gigstack import (
    ApiError,
    AuthenticationError,
    ConflictError,
    ConnectionError,
    GigstackError,
    LockedError,
    NotFoundError,
    PermissionError,
    RateLimitError,
    TimeoutError,
    ValidationError,
    WebhookSignatureError,
    parse_api_error,
)
from gigstack._errors import parse_retry_after

VECTORS = json.loads(
    (Path(__file__).resolve().parents[3] / "spec" / "test-vectors.json").read_text(encoding="utf-8")
)

CLASS_MAP: dict[str, type[GigstackError]] = {
    "AuthenticationError": AuthenticationError,
    "PermissionError": PermissionError,
    "NotFoundError": NotFoundError,
    "ValidationError": ValidationError,
    "ConflictError": ConflictError,
    "LockedError": LockedError,
    "RateLimitError": RateLimitError,
    "ApiError": ApiError,
    "TimeoutError": TimeoutError,
    "ConnectionError": ConnectionError,
    "WebhookSignatureError": WebhookSignatureError,
}


@pytest.mark.parametrize("vector", VECTORS["error_shapes"], ids=lambda v: v["name"])
def test_shared_error_vectors(vector: dict[str, object]) -> None:
    status = int(vector["status"])  # type: ignore[call-overload]
    err = parse_api_error(status, vector["body"], headers={"X-Request-Id": "req_vec_1"})

    expected_cls = CLASS_MAP[str(vector["expected_class"])]
    assert isinstance(err, expected_cls)
    assert isinstance(err, GigstackError)
    assert err.status_code == status
    assert err.request_id == "req_vec_1"
    assert err.raw_body == vector["body"]

    if "expected_code" in vector:
        assert err.code == vector["expected_code"]
    if "expected_message_contains" in vector:
        assert str(vector["expected_message_contains"]) in err.message
    if "expected_retryable" in vector and isinstance(err, RateLimitError):
        assert err.retryable is vector["expected_retryable"]


def test_additional_wire_shapes_and_status_subclasses() -> None:
    # 403 PermissionError
    e403 = parse_api_error(403, {"message": "API Key inválida."})
    assert isinstance(e403, PermissionError)
    assert e403.message == "API Key inválida."

    # 404 NotFoundError with simple string error
    e404 = parse_api_error(404, {"error": "Files not found"})
    assert isinstance(e404, NotFoundError)
    assert e404.message == "Files not found"
    assert e404.code is None

    # Legacy message array shape
    e400_arr = parse_api_error(400, {"message": ["field a required", "field b invalid"]})
    assert isinstance(e400_arr, ValidationError)
    assert "field a required" in e400_arr.message
    assert e400_arr.details == ["field a required", "field b invalid"]

    # Non-JSON HTML fallback
    e502 = parse_api_error(502, "<html>Bad Gateway</html>")
    assert isinstance(e502, ApiError)
    assert "Bad Gateway" in e502.message
    assert "ApiError(" in repr(e502)


def test_parse_retry_after_seconds_and_http_date() -> None:
    assert parse_retry_after({"Retry-After": "12"}) == 12.0
    assert parse_retry_after({"retry-after": "0"}) == 0.0
    assert parse_retry_after({"Retry-After": "Wed, 30 Dec 2026 17:01:00 GMT"}, now=1798650000.0) == 60.0
    assert parse_retry_after({"Retry-After": "not-a-date"}) is None
    assert parse_retry_after(None) is None
