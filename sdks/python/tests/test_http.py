from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from gigstack import (
    ApiError,
    AsyncGigstack,
    AuthenticationError,
    ConnectionError,
    Gigstack,
    RateLimitError,
    RequestOptions,
    TimeoutError,
    ValidationError,
)

VECTORS = json.loads(
    (Path(__file__).resolve().parents[3] / "spec" / "test-vectors.json").read_text(encoding="utf-8")
)


def test_env_fallbacks_and_no_secret_leak(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("GIGSTACK_API_KEY", "secret_env_key_do_not_leak")
    monkeypatch.setenv("GIGSTACK_BASE_URL", "http://localhost:8080/v2/")
    monkeypatch.setenv("GIGSTACK_TEAM", "team_env_123")

    seen: list[httpx.Request] = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append(req)
        return httpx.Response(200, json={"success": True, "data": {"id": "cli_1"}})

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(http_client=http) as client:
        assert client.base_url == "http://localhost:8080/v2"
        assert client.team == "team_env_123"
        assert "secret_env_key_do_not_leak" not in repr(client)

        data = client.clients.retrieve("cli_1")
        assert data == {"id": "cli_1"}
        assert seen[0].headers["authorization"] == "Bearer secret_env_key_do_not_leak"
        assert seen[0].url.params["team"] == "team_env_123"


def test_missing_api_key_allows_public_and_rejects_bearer(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GIGSTACK_API_KEY", raising=False)
    monkeypatch.delenv("GIGSTACK_TEAM", raising=False)

    def handler(req: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"status": "ok", "module": "auth"})

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(http_client=http) as client:
        health = client.auth.health()
        assert health["status"] == "ok"

        with pytest.raises(AuthenticationError):
            client.clients.retrieve("cli_1")


@pytest.mark.parametrize("bad_url", VECTORS["security"]["invalid_base_urls"])
def test_invalid_base_urls_rejected(bad_url: str) -> None:
    with pytest.raises(ValidationError):
        Gigstack(api_key="test", base_url=bad_url)


@pytest.mark.parametrize("good_url", VECTORS["security"]["valid_base_urls"])
def test_valid_base_urls_accepted(good_url: str) -> None:
    client = Gigstack(api_key="test", base_url=good_url)
    assert client.base_url == good_url.rstrip("/")
    client.close()


@pytest.mark.parametrize("bad_param", VECTORS["security"]["invalid_path_params"])
def test_invalid_path_params_rejected(bad_param: str) -> None:
    def handler(req: httpx.Request) -> httpx.Response:
        raise AssertionError("Transport should never be called for invalid path params")

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client, pytest.raises(ValidationError):
        client.clients.retrieve(bad_param)


@pytest.mark.parametrize("bad_key", VECTORS["security"]["invalid_idempotency_keys"])
def test_invalid_idempotency_keys_rejected(bad_key: str) -> None:
    def handler(req: httpx.Request) -> httpx.Response:
        raise AssertionError("Transport should never be called for invalid idempotency keys")

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client, pytest.raises(ValidationError):
        client.invoices.create_income(
            {"client": "cli_1"},
            options=RequestOptions(idempotency_key=bad_key),
        )


@pytest.mark.parametrize("good_key", VECTORS["security"]["valid_idempotency_keys"])
def test_valid_idempotency_keys_sent(good_key: str) -> None:
    seen: list[httpx.Request] = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append(req)
        return httpx.Response(200, json={"success": True, "data": {"id": "inv_1"}})

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        client.invoices.create_income(
            {"client": "cli_1"},
            options=RequestOptions(idempotency_key=good_key),
        )
        assert seen[0].headers["idempotency-key"] == good_key


def test_redirects_blocked_and_never_retried() -> None:
    calls = 0
    sleeps: list[float] = []

    def handler(req: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(302, headers={"location": "https://evil.example/steal"})

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http, max_retries=3, _sleep=sleeps.append) as client:
        with pytest.raises(ConnectionError) as exc_info:
            client.clients.retrieve("cli_1")
        assert exc_info.value.is_redirect_blocked is True
        assert exc_info.value.status_code == 302
        assert calls == 1
        assert sleeps == []


def test_team_conflict_validation() -> None:
    def handler(req: httpx.Request) -> httpx.Response:
        raise AssertionError("Transport must not run on team mismatch")

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", team="team_a", http_client=http) as client:
        with pytest.raises(ValidationError):
            client.clients.list({"team": "team_b"})

        with pytest.raises(ValidationError):
            client.clients.create(
                {"name": "Acme", "team": "team_b"},
                options=RequestOptions(team="team_a"),
            )


def test_http_200_success_false_raises_api_error() -> None:
    def handler(req: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "success": False,
                "error": {"code": "operation_unconfirmed", "message": "Did not confirm"},
                "data": {"id": "stale"},
            },
        )

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        with pytest.raises(ApiError) as exc_info:
            client.clients.retrieve("cli_1")
        assert exc_info.value.status_code == 200
        assert exc_info.value.code == "operation_unconfirmed"


def test_empty_204_and_raw_request() -> None:
    def handler(req: httpx.Request) -> httpx.Response:
        if req.method == "DELETE":
            return httpx.Response(204)
        return httpx.Response(
            200,
            json={"success": True, "data": {"id": "wh_1"}, "operation": {"id": "op_1"}},
            headers={"x-request-id": "req_999"},
        )

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        assert client.clients.delete("cli_1") is None
        raw = client.raw_request("POST", "/webhooks", body={"url": "https://example.com/hook"})
        assert raw.status_code == 200
        assert raw.headers["x-request-id"] == "req_999"
        assert raw.data["operation"]["id"] == "op_1"


def test_safe_retries_get_and_retry_after_without_real_sleep() -> None:
    attempts = 0
    sleeps: list[float] = []

    def handler(req: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return httpx.Response(
                429,
                headers={"Retry-After": "2"},
                json={"success": False, "error": {"code": "rate_limit_exceeded", "message": "Slow down"}},
            )
        if attempts == 2:
            return httpx.Response(503, json={"message": "Unavailable"})
        return httpx.Response(200, json={"success": True, "data": {"id": "cli_1"}})

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(
        api_key="test",
        http_client=http,
        max_retries=2,
        _sleep=sleeps.append,
        _rand=lambda: 0.0,
    ) as client:
        data = client.clients.retrieve("cli_1")
        assert data == {"id": "cli_1"}
        assert attempts == 3
        assert sleeps == [2.0, 1.0]


@pytest.mark.parametrize("quota_code", ["credit_limit", "test_stamp_limit", "daily_limit_exceeded"])
def test_non_transient_429_quota_never_retried(quota_code: str) -> None:
    attempts = 0
    sleeps: list[float] = []

    def handler(req: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        return httpx.Response(
            429,
            json={"success": False, "error": {"code": quota_code, "message": "Quota reached"}},
        )

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http, max_retries=3, _sleep=sleeps.append) as client:
        with pytest.raises(RateLimitError) as exc_info:
            client.clients.retrieve("cli_1")
        assert exc_info.value.retryable is False
        assert attempts == 1
        assert sleeps == []


def test_writes_not_retried_by_default_but_retried_when_opted_in_with_idempotency_key() -> None:
    attempts = 0
    sleeps: list[float] = []

    def handler(req: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return httpx.Response(503, json={"message": "Gateway busy"})
        return httpx.Response(200, json={"success": True, "data": {"id": "inv_ok"}})

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(
        api_key="test",
        http_client=http,
        max_retries=2,
        _sleep=sleeps.append,
        _rand=lambda: 0.0,
    ) as client:
        # Default: POST is NOT retried even on 503
        with pytest.raises(ApiError):
            client.invoices.create_income({"client": "cli_1"})
        assert attempts == 1
        assert sleeps == []

        # Opt-in retry_writes WITHOUT idempotency_key: still NOT retried
        attempts = 0
        with pytest.raises(ApiError):
            client.invoices.create_income(
                {"client": "cli_1"},
                options=RequestOptions(retry_writes=True),
            )
        assert attempts == 1

        # Opt-in retry_writes WITH idempotency_key: retried on 503
        attempts = 0
        result = client.invoices.create_income(
            {"client": "cli_1"},
            options=RequestOptions(retry_writes=True, idempotency_key="idem_write_retry_01"),
        )
        assert result == {"id": "inv_ok"}
        assert attempts == 2
        assert sleeps == [0.5]


def test_timeout_outcome_distinguishes_connect_vs_read() -> None:
    def connect_timeout(req: httpx.Request) -> httpx.Response:
        raise httpx.ConnectTimeout("connect timed out")

    def read_timeout(req: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("read timed out")

    with Gigstack(
        api_key="test",
        http_client=httpx.Client(transport=httpx.MockTransport(connect_timeout)),
        max_retries=0,
    ) as c1:
        with pytest.raises(TimeoutError) as e1:
            c1.clients.retrieve("cli_1")
        assert e1.value.outcome == "not_received"

    with Gigstack(
        api_key="test",
        http_client=httpx.Client(transport=httpx.MockTransport(read_timeout)),
        max_retries=0,
    ) as c2:
        with pytest.raises(TimeoutError) as e2:
            c2.clients.retrieve("cli_1")
        assert e2.value.outcome == "unknown"


async def test_async_retries_and_raw_request_without_real_sleep() -> None:
    attempts = 0
    sleeps: list[float] = []

    async def fake_sleep(delay: float) -> None:
        sleeps.append(delay)

    def handler(req: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return httpx.Response(502, json={"message": "Bad gateway"})
        return httpx.Response(200, json={"success": True, "data": {"id": "cli_async"}})

    http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    async with AsyncGigstack(
        api_key="test_async_secret",
        http_client=http,
        max_retries=2,
        _async_sleep=fake_sleep,
        _rand=lambda: 0.0,
    ) as client:
        assert "test_async_secret" not in repr(client)
        res = await client.clients.retrieve("cli_async")
        assert res == {"id": "cli_async"}
        assert attempts == 2
        assert sleeps == [0.5]

        raw = await client.raw_request("GET", "/clients/{id}", path_params={"id": "cli_async"})
        assert raw.status_code == 200
        assert raw.data["data"]["id"] == "cli_async"
