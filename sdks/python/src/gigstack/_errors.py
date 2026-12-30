from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any, Literal

NON_TRANSIENT_RATE_LIMIT_CODES: frozenset[str] = frozenset(
    {
        "credit_limit",
        "test_stamp_limit",
        "daily_limit_exceeded",
    }
)


class GigstackError(Exception):
    """Base exception for all gigstack SDK errors."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = None,
        code: str | None = None,
        details: Any = None,
        raw_body: Any = None,
        headers: Mapping[str, str] | None = None,
        request_id: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code
        self.details = details
        self.raw_body = raw_body
        self.headers: dict[str, str] | None = dict(headers) if headers is not None else None
        self.request_id = request_id

    def __repr__(self) -> str:
        parts = [f"message={self.message!r}"]
        if self.status_code is not None:
            parts.append(f"status_code={self.status_code!r}")
        if self.code is not None:
            parts.append(f"code={self.code!r}")
        if self.request_id is not None:
            parts.append(f"request_id={self.request_id!r}")
        return f"{self.__class__.__name__}({', '.join(parts)})"


class AuthenticationError(GigstackError):
    """Raised on HTTP 401 or when a bearer-authenticated endpoint is called without an API key."""


class PermissionError(GigstackError):
    """Raised on HTTP 403 (revoked key, plan gate, livemode mismatch, or missing Connect access)."""


class NotFoundError(GigstackError):
    """Raised on HTTP 404 when a requested resource does not exist."""


class ValidationError(GigstackError):
    """Raised on HTTP 400/422 or client-side validation errors (URL, path param, idempotency key, team conflict)."""


class ConflictError(GigstackError):
    """Raised on HTTP 409 (stale expected_generation/revision, duplicate claim, or cost mismatch)."""


class LockedError(GigstackError):
    """Raised on HTTP 423 when a team is frozen or pending deletion."""


class RateLimitError(GigstackError):
    """Raised on HTTP 429 (rate limit or quota exhaustion)."""

    def __init__(
        self,
        message: str,
        *,
        status_code: int | None = 429,
        code: str | None = None,
        details: Any = None,
        raw_body: Any = None,
        headers: Mapping[str, str] | None = None,
        request_id: str | None = None,
        retry_after: float | None = None,
    ) -> None:
        super().__init__(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=raw_body,
            headers=headers,
            request_id=request_id,
        )
        self.retry_after = retry_after

    @property
    def retryable(self) -> bool:
        """Whether this 429 response represents a transient throttle rather than a business quota."""
        return self.code not in NON_TRANSIENT_RATE_LIMIT_CODES


class ApiError(GigstackError):
    """Raised on HTTP 5xx, other unexpected 4xx statuses, or HTTP 200 responses with success=false."""


class TimeoutError(GigstackError):
    """Raised when an HTTP request exceeds the configured timeout."""

    def __init__(
        self,
        message: str,
        *,
        outcome: Literal["not_received", "unknown"] = "unknown",
        status_code: int | None = None,
        code: str | None = None,
        details: Any = None,
        raw_body: Any = None,
        headers: Mapping[str, str] | None = None,
        request_id: str | None = None,
    ) -> None:
        super().__init__(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=raw_body,
            headers=headers,
            request_id=request_id,
        )
        self.outcome = outcome


class ConnectionError(GigstackError):
    """Raised on network/DNS/TLS failures or blocked HTTP redirects."""

    def __init__(
        self,
        message: str,
        *,
        is_redirect_blocked: bool = False,
        status_code: int | None = None,
        code: str | None = None,
        details: Any = None,
        raw_body: Any = None,
        headers: Mapping[str, str] | None = None,
        request_id: str | None = None,
    ) -> None:
        super().__init__(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=raw_body,
            headers=headers,
            request_id=request_id,
        )
        self.is_redirect_blocked = is_redirect_blocked


class WebhookSignatureError(GigstackError):
    """Raised when webhook signature verification or replay validation fails."""


def _as_non_empty_str(value: Any) -> str | None:
    if isinstance(value, str):
        stripped = value.strip()
        return stripped if stripped else None
    return None


def _get_header_ci(headers: Mapping[str, str] | None, name: str) -> str | None:
    if not headers:
        return None
    target = name.lower()
    for k, v in headers.items():
        if k.lower() == target:
            return v
    return None


def extract_request_id(headers: Mapping[str, str] | None) -> str | None:
    """Extract request or trace identifier from response headers."""
    for candidate in ("x-request-id", "request-id", "x-cloud-trace-context"):
        val = _get_header_ci(headers, candidate)
        if val:
            return val
    return None


def parse_retry_after(
    headers: Mapping[str, str] | None,
    *,
    now: float | None = None,
) -> float | None:
    """Parse HTTP Retry-After header (delta-seconds or HTTP-date) into non-negative seconds."""
    raw = _get_header_ci(headers, "retry-after")
    if not raw:
        return None
    value = raw.strip()
    if not value:
        return None
    try:
        seconds = float(value)
        return max(0.0, seconds)
    except ValueError:
        pass
    try:
        dt = parsedate_to_datetime(value)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        now_ts = datetime.now(timezone.utc).timestamp() if now is None else now
        return max(0.0, dt.timestamp() - now_ts)
    except (TypeError, ValueError, OverflowError):
        return None


def parse_api_error(
    status_code: int,
    body: Any,
    *,
    headers: Mapping[str, str] | None = None,
) -> GigstackError:
    """Normalize all 5 gigstack API v2 wire error shapes (and non-JSON fallbacks) into typed exceptions."""
    code: str | None = None
    message: str | None = None
    details: Any = None

    if isinstance(body, Mapping):
        err_field = body.get("error")
        msg_field = body.get("message")

        # Shape 1: Standardized { success: false, error: { code, message, details } }
        if isinstance(err_field, Mapping):
            code = _as_non_empty_str(err_field.get("code"))
            message = _as_non_empty_str(err_field.get("message")) or _as_non_empty_str(msg_field)
            details = err_field.get("details")
        # Shape 4: CFDI / PAC { message: { error, code } }
        elif isinstance(msg_field, Mapping):
            code = _as_non_empty_str(msg_field.get("code"))
            message = _as_non_empty_str(msg_field.get("error")) or _as_non_empty_str(
                msg_field.get("message")
            )
            details = msg_field.get("details") if "details" in msg_field else dict(msg_field)
        else:
            # Shape 2 (Auth / Gateway) & Shape 5 (Simple string / cost rejection)
            if isinstance(err_field, str) and err_field.strip():
                err_str = err_field.strip()
                msg_str = _as_non_empty_str(msg_field)
                err_desc = _as_non_empty_str(body.get("error_description"))
                if msg_str or err_desc:
                    code = err_str
                    message = msg_str or err_desc
                elif " " not in err_str:
                    code = err_str
                    message = err_str
                else:
                    message = err_str

            # Shape 3: Legacy / Draft validator message array or errors array
            if isinstance(msg_field, list):
                details = list(msg_field)
                if not message:
                    joined = "; ".join(str(item) for item in msg_field if item is not None)
                    message = joined or None
            elif isinstance(msg_field, str) and not message:
                message = _as_non_empty_str(msg_field)

            if "errors" in body and body.get("errors") is not None:
                details = body.get("errors")

            if details is None and "data" in body and body.get("data") is not None:
                details = body.get("data")

            if code is None:
                raw_code = body.get("code")
                if isinstance(raw_code, str) and raw_code.strip():
                    code = raw_code.strip()

            if message is None:
                message = _as_non_empty_str(body.get("error_description"))
    elif isinstance(body, (bytes, bytearray)):
        decoded = body.decode("utf-8", errors="replace").strip()
        message = decoded or None
    elif isinstance(body, str):
        message = body.strip() or None

    if not message:
        message = f"gigstack API request failed with HTTP {status_code}"

    request_id = extract_request_id(headers)

    if status_code == 401:
        return AuthenticationError(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=body,
            headers=headers,
            request_id=request_id,
        )
    if status_code == 403:
        return PermissionError(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=body,
            headers=headers,
            request_id=request_id,
        )
    if status_code == 404:
        return NotFoundError(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=body,
            headers=headers,
            request_id=request_id,
        )
    if status_code in (400, 422):
        return ValidationError(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=body,
            headers=headers,
            request_id=request_id,
        )
    if status_code == 409:
        return ConflictError(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=body,
            headers=headers,
            request_id=request_id,
        )
    if status_code == 423:
        return LockedError(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=body,
            headers=headers,
            request_id=request_id,
        )
    if status_code == 429:
        return RateLimitError(
            message,
            status_code=status_code,
            code=code,
            details=details,
            raw_body=body,
            headers=headers,
            request_id=request_id,
            retry_after=parse_retry_after(headers),
        )
    return ApiError(
        message,
        status_code=status_code,
        code=code,
        details=details,
        raw_body=body,
        headers=headers,
        request_id=request_id,
    )
