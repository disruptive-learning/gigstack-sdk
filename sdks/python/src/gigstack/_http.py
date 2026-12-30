from __future__ import annotations

import asyncio
import json
import os
import random
import re
import time
from collections.abc import Awaitable, Mapping
from typing import Any, Callable, Literal
from urllib.parse import quote, urlsplit

import httpx

from ._errors import (
    AuthenticationError,
    ConnectionError,
    GigstackError,
    RateLimitError,
    TimeoutError,
    ValidationError,
    parse_api_error,
    parse_retry_after,
)
from ._files import FileUpload
from ._pagination import Page
from ._version import DEFAULT_BASE_URL, USER_AGENT
from .types.models import RawResponse, RequestOptions

AuthMode = Literal["bearer", "none", "oauth2_public"]
UnwrapMode = Literal["data", "page", "raw"]
ContentTypeMode = Literal[
    "application/json",
    "multipart/form-data",
    "application/x-www-form-urlencoded",
]

IDEMPOTENCY_KEY_RE = re.compile(r"^[A-Za-z0-9._:-]{8,128}$")
_ALLOWED_HTTP_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})
_MAX_BACKOFF_SECONDS = 30.0
_READ_METHODS = frozenset({"GET", "HEAD"})
_RETRYABLE_READ_STATUSES = frozenset({500, 502, 503, 504})
_RETRYABLE_WRITE_STATUSES = frozenset({502, 503, 504})


def validate_base_url(base_url: str) -> str:
    """Validate and normalize the gigstack API base URL."""
    if not isinstance(base_url, str) or not base_url.strip():
        raise ValidationError("base_url must be a non-empty URL string.")

    cleaned = base_url.strip()
    parsed = urlsplit(cleaned)

    if parsed.scheme not in ("https", "http"):
        raise ValidationError(
            f"Unsupported base_url scheme {parsed.scheme!r}; only https:// (or http:// on localhost) is allowed."
        )
    if not parsed.hostname:
        raise ValidationError("base_url must include a valid host.")
    if parsed.username is not None or parsed.password is not None or "@" in parsed.netloc:
        raise ValidationError("base_url must not contain embedded credentials.")
    if parsed.query or parsed.fragment:
        raise ValidationError("base_url must not contain query parameters or fragments.")
    if parsed.scheme == "http" and parsed.hostname.lower() not in _ALLOWED_HTTP_HOSTS:
        raise ValidationError(
            "Insecure http:// base_url is only permitted for localhost, 127.0.0.1, or [::1]."
        )

    return cleaned.rstrip("/")


def encode_path_param(name: str, value: str) -> str:
    """Validate a path parameter against traversal/injection attacks and percent-encode it."""
    if not isinstance(value, str) or not value:
        raise ValidationError(f"Path parameter {name!r} must be a non-empty string.")
    if value in (".", "..") or ".." in value:
        raise ValidationError(f"Path parameter {name!r} contains forbidden traversal sequence.")
    if "%2e" in value.lower():
        raise ValidationError(f"Path parameter {name!r} contains forbidden encoded traversal sequence.")
    for forbidden in ("/", "\\", "?", "#"):
        if forbidden in value:
            raise ValidationError(
                f"Path parameter {name!r} contains forbidden character {forbidden!r}."
            )
    for ch in value:
        code_point = ord(ch)
        if code_point <= 0x1F or code_point == 0x7F:
            raise ValidationError(f"Path parameter {name!r} contains forbidden control character.")
    return quote(value, safe="")


def build_relative_path(
    template: str,
    path_params: Mapping[str, str] | None = None,
) -> str:
    """Safely interpolate path parameters into a relative API path template."""
    if not path_params:
        return template if template.startswith("/") else f"/{template}"

    def _replace(match: re.Match[str]) -> str:
        param_name = match.group(1)
        if param_name not in path_params:
            raise ValidationError(f"Missing required path parameter {param_name!r}.")
        return encode_path_param(param_name, path_params[param_name])

    resolved = re.sub(r"\{([^}]+)\}", _replace, template)
    return resolved if resolved.startswith("/") else f"/{resolved}"


def resolve_request_url(base_url: str, relative_path: str) -> str:
    """Join base_url and relative_path and verify the resolved URL stays under base_url."""
    if not relative_path.startswith("/"):
        relative_path = f"/{relative_path}"
    full_url = f"{base_url}{relative_path}"
    base_parsed = urlsplit(base_url)
    full_parsed = urlsplit(full_url)

    if full_parsed.scheme != base_parsed.scheme or full_parsed.netloc != base_parsed.netloc:
        raise ValidationError("Resolved request URL escaped the configured base_url origin.")

    base_path = base_parsed.path.rstrip("/")
    full_path = full_parsed.path
    if base_path and not (full_path == base_path or full_path.startswith(f"{base_path}/")):
        raise ValidationError("Resolved request URL escaped the configured base_url path prefix.")
    if "/../" in full_path or full_path.endswith("/.."):
        raise ValidationError("Resolved request URL contains path traversal segments.")
    return full_url


def validate_idempotency_key(key: str) -> str:
    """Validate an Idempotency-Key header value against gigstack API v2 rules."""
    if not isinstance(key, str) or not IDEMPOTENCY_KEY_RE.fullmatch(key):
        raise ValidationError(
            "idempotency_key must match ^[A-Za-z0-9._:-]{8,128}$."
        )
    return key


def _clean_query_params(params: Mapping[str, Any] | None) -> dict[str, Any]:
    if not params:
        return {}
    cleaned: dict[str, Any] = {}
    for k, v in params.items():
        if v is None:
            continue
        if isinstance(v, bool):
            cleaned[k] = "true" if v else "false"
        else:
            cleaned[k] = v
    return cleaned


def _prepare_multipart(
    files: Mapping[str, FileUpload] | None,
    form_fields: Mapping[str, Any] | None,
) -> tuple[dict[str, tuple[str, bytes] | tuple[str, bytes, str]], dict[str, str]]:
    httpx_files: dict[str, tuple[str, bytes] | tuple[str, bytes, str]] = {}
    if files:
        for field_name, upload in files.items():
            httpx_files[field_name] = upload.as_httpx_tuple()

    httpx_data: dict[str, str] = {}
    if form_fields:
        for field_name, value in form_fields.items():
            if value is None:
                continue
            if isinstance(value, bool):
                httpx_data[field_name] = "true" if value else "false"
            else:
                httpx_data[field_name] = str(value)
    return httpx_files, httpx_data


def _prepare_form_urlencoded(body: Mapping[str, Any] | None) -> dict[str, str]:
    if not body:
        return {}
    result: dict[str, str] = {}
    for key, value in body.items():
        if value is None:
            continue
        if isinstance(value, bool):
            result[key] = "true" if value else "false"
        else:
            result[key] = str(value)
    return result


class _BaseTransport:
    """Shared configuration, security guards, retry math, and response unwrapping."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        team: str | None = None,
        default_headers: Mapping[str, str] | None = None,
        _rand: Callable[[], float] | None = None,
    ) -> None:
        resolved_key = api_key if api_key is not None else os.environ.get("GIGSTACK_API_KEY")
        self._api_key: str | None = resolved_key.strip() if isinstance(resolved_key, str) and resolved_key.strip() else None

        raw_base = base_url if base_url is not None else os.environ.get("GIGSTACK_BASE_URL") or DEFAULT_BASE_URL
        self.base_url: str = validate_base_url(raw_base)

        if timeout <= 0:
            raise ValidationError("timeout must be a positive number of seconds.")
        self.timeout: float = float(timeout)

        if max_retries < 0:
            raise ValidationError("max_retries must be >= 0.")
        self.max_retries: int = int(max_retries)

        resolved_team = team if team is not None else os.environ.get("GIGSTACK_TEAM")
        self.team: str | None = resolved_team.strip() if isinstance(resolved_team, str) and resolved_team.strip() else None

        self.default_headers: dict[str, str] = dict(default_headers) if default_headers else {}
        self._rand: Callable[[], float] = _rand or random.random

    def _build_request_inputs(
        self,
        method: str,
        path_template: str,
        *,
        path_params: Mapping[str, str] | None = None,
        params: Mapping[str, Any] | None = None,
        body: Mapping[str, Any] | None = None,
        files: Mapping[str, FileUpload] | None = None,
        form_fields: Mapping[str, Any] | None = None,
        content_type: ContentTypeMode | None = None,
        auth: AuthMode = "bearer",
        options: RequestOptions | None = None,
    ) -> tuple[str, dict[str, Any], dict[str, str], dict[str, Any], int, float, bool, bool]:
        upper_method = method.upper()
        relative_path = build_relative_path(path_template, path_params)
        url = resolve_request_url(self.base_url, relative_path)

        query = _clean_query_params(params)

        # Team resolution and conflict validation
        explicit_team = options.team if (options and options.team is not None) else self.team
        if explicit_team is not None:
            if "team" in query and str(query["team"]) != explicit_team:
                raise ValidationError(
                    f"Conflicting team values: option/client team={explicit_team!r} vs query team={query['team']!r}."
                )
            if isinstance(body, Mapping) and body.get("team") is not None and str(body["team"]) != explicit_team:
                raise ValidationError(
                    f"Conflicting team values: option/client team={explicit_team!r} vs body team={body['team']!r}."
                )
            if (auth == "bearer" or (options is not None and options.team is not None)) and "team" not in query:
                query["team"] = explicit_team

        # Header assembly: default_headers -> extra_headers -> Accept -> User-Agent -> Authorization -> Idempotency-Key
        headers: dict[str, str] = {}
        for k, v in self.default_headers.items():
            if k.lower() not in ("authorization", "user-agent", "x-gigstack-client"):
                headers[k] = v
        if options and options.extra_headers:
            for k, v in options.extra_headers.items():
                if k.lower() not in ("authorization", "user-agent", "x-gigstack-client"):
                    headers[k] = v

        if not any(k.lower() == "accept" for k in headers):
            headers["Accept"] = "application/json"

        headers["User-Agent"] = USER_AGENT

        if auth == "bearer":
            if not self._api_key:
                raise AuthenticationError(
                    "Missing gigstack API key. Pass api_key=... or set the GIGSTACK_API_KEY environment variable."
                )
            headers["Authorization"] = f"Bearer {self._api_key}"

        has_idempotency_header = False
        if options and options.idempotency_key is not None:
            validated_key = validate_idempotency_key(options.idempotency_key)
            headers["Idempotency-Key"] = validated_key
            has_idempotency_header = True
        else:
            for k, v in list(headers.items()):
                if k.lower() == "idempotency-key":
                    validate_idempotency_key(v)
                    has_idempotency_header = True

        # Body encoding (never send a body on GET/HEAD)
        request_kwargs: dict[str, Any] = {}
        if upper_method not in _READ_METHODS:
            if content_type == "multipart/form-data" or files:
                # Never manually set Content-Type; httpx generates multipart boundary.
                for k in list(headers.keys()):
                    if k.lower() == "content-type":
                        del headers[k]
                httpx_files, httpx_data = _prepare_multipart(files, form_fields or body)
                request_kwargs["files"] = httpx_files
                if httpx_data:
                    request_kwargs["data"] = httpx_data
            elif content_type == "application/x-www-form-urlencoded":
                request_kwargs["data"] = _prepare_form_urlencoded(body)
            elif content_type == "application/json":
                request_kwargs["json"] = dict(body) if body is not None else {}
            elif body is not None:
                request_kwargs["json"] = dict(body)

        max_retries = (
            options.max_retries
            if (options is not None and options.max_retries is not None)
            else self.max_retries
        )
        if max_retries < 0:
            raise ValidationError("max_retries must be >= 0.")

        timeout = (
            options.timeout
            if (options is not None and options.timeout is not None)
            else self.timeout
        )
        if timeout <= 0:
            raise ValidationError("timeout must be a positive number of seconds.")

        retry_writes = bool(options.retry_writes) if options is not None else False
        return (
            url,
            query,
            headers,
            request_kwargs,
            max_retries,
            float(timeout),
            retry_writes,
            has_idempotency_header,
        )

    def _compute_backoff(self, attempt: int, headers: Mapping[str, str] | None = None) -> float:
        retry_after = parse_retry_after(headers)
        if retry_after is not None:
            return min(retry_after, _MAX_BACKOFF_SECONDS)
        base_delay = 0.5 * (2 ** (attempt - 1))
        jitter = self._rand() * 0.25
        return float(min(_MAX_BACKOFF_SECONDS, base_delay + jitter))

    def _should_retry_status(
        self,
        *,
        method: str,
        status_code: int,
        error: GigstackError,
        retry_writes: bool,
        has_idempotency_header: bool,
    ) -> bool:
        is_read = method in _READ_METHODS
        if status_code == 429:
            if isinstance(error, RateLimitError) and not error.retryable:
                return False
            if is_read:
                return True
            return retry_writes and has_idempotency_header

        if is_read and status_code in _RETRYABLE_READ_STATUSES:
            return True
        return bool(
            not is_read
            and retry_writes
            and has_idempotency_header
            and status_code in _RETRYABLE_WRITE_STATUSES
        )

    def _decode_response(
        self,
        response: httpx.Response,
        *,
        unwrap_mode: UnwrapMode,
        raw_envelope: bool = False,
    ) -> Any:
        headers_dict = dict(response.headers)
        status = response.status_code

        # Block any 3xx redirect (follow_redirects=False is enforced on every call)
        if 300 <= status < 400:
            raise ConnectionError(
                f"HTTP redirect ({status}) blocked for security.",
                is_redirect_blocked=True,
                status_code=status,
                headers=headers_dict,
            )

        content = response.content
        content_type = response.headers.get("content-type", "").lower()

        if status >= 400:
            parsed_error_body: Any = None
            if content:
                if "json" in content_type:
                    try:
                        parsed_error_body = response.json()
                    except json.JSONDecodeError:
                        parsed_error_body = response.text
                else:
                    try:
                        parsed_error_body = response.json()
                    except json.JSONDecodeError:
                        parsed_error_body = response.text
            raise parse_api_error(status, parsed_error_body, headers=headers_dict)

        # Empty 2xx / 204 No Content
        if status == 204 or not content:
            empty_data: Any = Page(data=[]) if (unwrap_mode == "page" and not raw_envelope) else None
            if raw_envelope:
                return RawResponse(status_code=status, headers=headers_dict, data=empty_data, content=content)
            return empty_data

        # Non-JSON responses (e.g. raw XML payroll download, HTML OAuth2 authorize, binary payloads)
        if "json" not in content_type:
            if "xml" in content_type or "pdf" in content_type or "zip" in content_type or "octet-stream" in content_type:
                non_json_data: Any = content
            elif "html" in content_type or "text/" in content_type:
                non_json_data = response.text
            else:
                try:
                    non_json_data = response.json()
                except json.JSONDecodeError:
                    non_json_data = response.text
            if not isinstance(non_json_data, (dict, list)):
                if raw_envelope:
                    return RawResponse(
                        status_code=status,
                        headers=headers_dict,
                        data=non_json_data,
                        content=content,
                    )
                return non_json_data
            parsed = non_json_data
        else:
            try:
                parsed = response.json()
            except json.JSONDecodeError as exc:
                raise parse_api_error(status, response.text, headers=headers_dict) from exc

        # Negative HTTP 200 guard: { "success": false, ... } MUST ALWAYS raise
        if isinstance(parsed, Mapping) and parsed.get("success") is False:
            raise parse_api_error(status, parsed, headers=headers_dict)

        if raw_envelope:
            return RawResponse(status_code=status, headers=headers_dict, data=parsed, content=content)

        if unwrap_mode == "raw":
            return parsed
        if unwrap_mode == "page":
            return Page.from_response(parsed)
        # unwrap_mode == "data"
        if isinstance(parsed, Mapping) and "data" in parsed:
            return parsed["data"]
        return parsed


class SyncTransport(_BaseTransport):
    """Synchronous httpx transport with security guards and safe retries."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        team: str | None = None,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
        _sleep: Callable[[float], None] | None = None,
        _rand: Callable[[], float] | None = None,
    ) -> None:
        super().__init__(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            team=team,
            default_headers=default_headers,
            _rand=_rand,
        )
        self._owns_client = http_client is None
        self._client = (
            http_client
            if http_client is not None
            else httpx.Client(follow_redirects=False, timeout=self.timeout)
        )
        self._sleep: Callable[[float], None] = _sleep or time.sleep

    def close(self) -> None:
        if self._owns_client:
            self._client.close()

    def request(
        self,
        method: str,
        path_template: str,
        *,
        path_params: Mapping[str, str] | None = None,
        params: Mapping[str, Any] | None = None,
        body: Mapping[str, Any] | None = None,
        files: Mapping[str, FileUpload] | None = None,
        form_fields: Mapping[str, Any] | None = None,
        content_type: ContentTypeMode | None = None,
        auth: AuthMode = "bearer",
        unwrap_mode: UnwrapMode = "data",
        options: RequestOptions | None = None,
        raw_envelope: bool = False,
    ) -> Any:
        (
            url,
            query,
            headers,
            request_kwargs,
            max_retries,
            timeout,
            retry_writes,
            has_idempotency_header,
        ) = self._build_request_inputs(
            method,
            path_template,
            path_params=path_params,
            params=params,
            body=body,
            files=files,
            form_fields=form_fields,
            content_type=content_type,
            auth=auth,
            options=options,
        )
        upper_method = method.upper()
        is_read = upper_method in _READ_METHODS

        attempt = 0
        while True:
            attempt += 1
            try:
                response = self._client.request(
                    upper_method,
                    url,
                    params=query or None,
                    headers=headers,
                    timeout=timeout,
                    follow_redirects=False,
                    **request_kwargs,
                )
            except httpx.TimeoutException as exc:
                outcome: Literal["not_received", "unknown"] = (
                    "not_received" if isinstance(exc, httpx.ConnectTimeout) else "unknown"
                )
                err: GigstackError = TimeoutError(
                    f"Request to gigstack API timed out after {timeout}s.",
                    outcome=outcome,
                )
                if is_read and attempt <= max_retries:
                    self._sleep(self._compute_backoff(attempt))
                    continue
                raise err from exc
            except httpx.TransportError as exc:
                conn_err = ConnectionError(f"Network error communicating with gigstack API: {exc}")
                if is_read and attempt <= max_retries:
                    self._sleep(self._compute_backoff(attempt))
                    continue
                raise conn_err from exc

            try:
                return self._decode_response(
                    response,
                    unwrap_mode=unwrap_mode,
                    raw_envelope=raw_envelope,
                )
            except GigstackError as exc:
                if isinstance(exc, ConnectionError) and exc.is_redirect_blocked:
                    raise
                if (
                    exc.status_code is not None
                    and attempt <= max_retries
                    and self._should_retry_status(
                        method=upper_method,
                        status_code=exc.status_code,
                        error=exc,
                        retry_writes=retry_writes,
                        has_idempotency_header=has_idempotency_header,
                    )
                ):
                    self._sleep(self._compute_backoff(attempt, headers=exc.headers))
                    continue
                raise


class AsyncTransport(_BaseTransport):
    """Asynchronous httpx transport with security guards and safe retries."""

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        team: str | None = None,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.AsyncClient | None = None,
        _async_sleep: Callable[[float], Awaitable[None]] | None = None,
        _rand: Callable[[], float] | None = None,
    ) -> None:
        super().__init__(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            team=team,
            default_headers=default_headers,
            _rand=_rand,
        )
        self._owns_client = http_client is None
        self._client = (
            http_client
            if http_client is not None
            else httpx.AsyncClient(follow_redirects=False, timeout=self.timeout)
        )
        self._async_sleep: Callable[[float], Awaitable[None]] = _async_sleep or asyncio.sleep

    async def aclose(self) -> None:
        if self._owns_client:
            await self._client.aclose()

    async def request(
        self,
        method: str,
        path_template: str,
        *,
        path_params: Mapping[str, str] | None = None,
        params: Mapping[str, Any] | None = None,
        body: Mapping[str, Any] | None = None,
        files: Mapping[str, FileUpload] | None = None,
        form_fields: Mapping[str, Any] | None = None,
        content_type: ContentTypeMode | None = None,
        auth: AuthMode = "bearer",
        unwrap_mode: UnwrapMode = "data",
        options: RequestOptions | None = None,
        raw_envelope: bool = False,
    ) -> Any:
        (
            url,
            query,
            headers,
            request_kwargs,
            max_retries,
            timeout,
            retry_writes,
            has_idempotency_header,
        ) = self._build_request_inputs(
            method,
            path_template,
            path_params=path_params,
            params=params,
            body=body,
            files=files,
            form_fields=form_fields,
            content_type=content_type,
            auth=auth,
            options=options,
        )
        upper_method = method.upper()
        is_read = upper_method in _READ_METHODS

        attempt = 0
        while True:
            attempt += 1
            try:
                response = await self._client.request(
                    upper_method,
                    url,
                    params=query or None,
                    headers=headers,
                    timeout=timeout,
                    follow_redirects=False,
                    **request_kwargs,
                )
            except httpx.TimeoutException as exc:
                outcome: Literal["not_received", "unknown"] = (
                    "not_received" if isinstance(exc, httpx.ConnectTimeout) else "unknown"
                )
                err: GigstackError = TimeoutError(
                    f"Request to gigstack API timed out after {timeout}s.",
                    outcome=outcome,
                )
                if is_read and attempt <= max_retries:
                    await self._async_sleep(self._compute_backoff(attempt))
                    continue
                raise err from exc
            except httpx.TransportError as exc:
                conn_err = ConnectionError(f"Network error communicating with gigstack API: {exc}")
                if is_read and attempt <= max_retries:
                    await self._async_sleep(self._compute_backoff(attempt))
                    continue
                raise conn_err from exc

            try:
                return self._decode_response(
                    response,
                    unwrap_mode=unwrap_mode,
                    raw_envelope=raw_envelope,
                )
            except GigstackError as exc:
                if isinstance(exc, ConnectionError) and exc.is_redirect_blocked:
                    raise
                if (
                    exc.status_code is not None
                    and attempt <= max_retries
                    and self._should_retry_status(
                        method=upper_method,
                        status_code=exc.status_code,
                        error=exc,
                        retry_writes=retry_writes,
                        has_idempotency_header=has_idempotency_header,
                    )
                ):
                    await self._async_sleep(self._compute_backoff(attempt, headers=exc.headers))
                    continue
                raise
