from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

import httpx

from gigstack import AsyncGigstack, FileUpload, Gigstack, Page, RequestOptions

SPEC_PATH = Path(__file__).resolve().parents[3] / "spec" / "sdk-operations.json"
SPEC_DOC = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
OPERATIONS: list[dict[str, Any]] = SPEC_DOC["operations"]
PAGINATED_OPERATIONS: list[dict[str, Any]] = [op for op in OPERATIONS if op["pagination"] is not None]

MULTIPART_FIXTURES: dict[tuple[str, str], dict[str, Any]] = {
    ("branding", "upload_logo"): {
        "file": FileUpload("logo.png", b"\x89PNG\r\n\x1a\n", "image/png"),
    },
    ("clients", "upload_support_document"): {
        "file": FileUpload("doc.pdf", b"%PDF-1.4", "application/pdf"),
        "document_type": "csf",
        "name": "Constancia",
    },
    ("clients", "upload_csf"): {
        "file": FileUpload("csf.pdf", b"%PDF-1.4", "application/pdf"),
    },
    ("invoices", "upload_support_document"): {
        "file": FileUpload("support.pdf", b"%PDF-1.4", "application/pdf"),
        "document_type": "purchase_order",
    },
    ("payments", "upload_support_document"): {
        "file": FileUpload("receipt.pdf", b"%PDF-1.4", "application/pdf"),
        "document_type": "proof_of_payment",
    },
    ("platform_payouts", "create_run"): {
        "movements_file": FileUpload("movements.csv", b"id,amount\n1,100\n", "text/csv"),
        "commissions_file": FileUpload("commissions.csv", b"id,fee\n1,5\n", "text/csv"),
    },
    ("sat_bulk_download", "upload_fiel"): {
        "cert": FileUpload("cert.cer", b"CERTBYTES", "application/x-x509-ca-cert"),
        "key": FileUpload("key.key", b"KEYBYTES", "application/octet-stream"),
        "password": "test-fiel-password",
    },
    ("teams", "connect_sat"): {
        "cert": FileUpload("cert.cer", b"CERTBYTES", "application/x-x509-ca-cert"),
        "key": FileUpload("key.key", b"KEYBYTES", "application/octet-stream"),
        "key_pass": "test-csd-password",
    },
}


def _to_snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def _mock_response_for_op(op: dict[str, Any]) -> httpx.Response:
    envelope = op["envelope_style"]
    op_id = op["operationId"]
    resp_cts = op.get("response_content_types") or []

    if resp_cts == ["text/html"]:
        return httpx.Response(200, text="<html><body>authorize</body></html>", headers={"content-type": "text/html"})

    if envelope == "list_next":
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": f"item_{op_id}"}],
                "next": None,
                "has_more": False,
                "total_results": 1,
            },
        )
    if envelope == "list_cursor":
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": f"item_{op_id}"}],
                "next_cursor": None,
                "has_more": False,
            },
        )
    if envelope == "list_page":
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": f"item_{op_id}"}],
                "found": 1,
                "page": 1,
                "per_page": 10,
            },
        )
    if envelope == "list_starting_after":
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": [{"id": f"item_{op_id}"}],
                "next": None,
                "has_more": False,
            },
        )
    if envelope == "message_data":
        return httpx.Response(
            200,
            json={"message": "OK", "data": {"id": f"res_{op_id}"}},
        )
    if envelope == "health":
        return httpx.Response(200, json={"status": "ok", "module": op["resource_snake"]})
    if envelope == "raw":
        return httpx.Response(200, json={"ok": True, "operationId": op_id})
    # standard
    return httpx.Response(
        200,
        json={"success": True, "data": {"id": f"res_{op_id}"}, "timestamp": 1767225600000},
    )


def _build_call_args(op: dict[str, Any]) -> tuple[list[Any], dict[str, Any], str]:
    path_values: list[str] = []
    expected_path = "/v2" + op["relative_path"]
    for idx, p in enumerate(op["path_params"]):
        # Include URL-encodable character on first param to prove encoding works across endpoints.
        val = f"test_{_to_snake(p)}+{idx}"
        path_values.append(val)
        expected_path = expected_path.replace(f"{{{p}}}", quote(val, safe=""))

    kwargs: dict[str, Any] = {}
    req_query = op.get("required_query_params") or []
    if req_query:
        kwargs["params"] = {q: f"val_{q}" for q in req_query}

    req_headers = op.get("required_header_params") or []
    if "Idempotency-Key" in req_headers:
        kwargs["options"] = RequestOptions(idempotency_key="idem_parity_test_0001")

    mp_key = (op["resource_snake"], op["method_snake"])
    if mp_key in MULTIPART_FIXTURES:
        kwargs.update(MULTIPART_FIXTURES[mp_key])
    elif op["has_body"]:
        body: dict[str, Any] = {}
        for field in op.get("required_body_fields") or []:
            body[field] = f"val_{field}"
        if not body:
            body = {"sample": True}
        kwargs["body"] = body

    return path_values, kwargs, expected_path


def _assert_request_and_result(
    op: dict[str, Any],
    captured: httpx.Request,
    expected_path: str,
    result: Any,
) -> None:
    assert captured.method == op["http_method"]
    wire_path = captured.url.raw_path.split(b"?", 1)[0].decode("ascii")
    assert wire_path == expected_path

    # User-Agent & forbidden X-Gigstack-Client
    assert captured.headers.get("user-agent", "").startswith("gigstack-sdk-python/")
    assert "x-gigstack-client" not in {k.lower() for k in captured.headers}

    # Auth check
    if op["auth"] == "bearer":
        assert captured.headers.get("authorization") == "Bearer test_parity_key"
    else:
        assert "authorization" not in {k.lower() for k in captured.headers}

    # Content-Type check
    ct = captured.headers.get("content-type", "")
    expected_ct = op["content_type"]
    if expected_ct == "multipart/form-data":
        assert ct.startswith("multipart/form-data; boundary=")
    elif expected_ct == "application/x-www-form-urlencoded":
        assert ct.startswith("application/x-www-form-urlencoded")
    elif expected_ct == "application/json":
        assert ct.startswith("application/json")

    # Unwrap check
    unwrap_mode = op["unwrap_mode"]
    if unwrap_mode == "page":
        assert isinstance(result, Page)
        assert len(result.data) == 1
        assert result.data[0]["id"] == f"item_{op['operationId']}"
    elif unwrap_mode == "data":
        assert isinstance(result, dict)
        assert result["id"] == f"res_{op['operationId']}"
    else:
        if op.get("response_content_types") == ["text/html"]:
            assert isinstance(result, str)
            assert "authorize" in result
        else:
            assert isinstance(result, dict)


def test_spec_counts_match_expected() -> None:
    assert len(OPERATIONS) == 378
    assert len(SPEC_DOC["resources"]) == 30
    assert len(PAGINATED_OPERATIONS) == 40


def test_sync_all_378_operations_parity() -> None:
    current_op: dict[str, Any] = {}
    captured_requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured_requests.append(request)
        return _mock_response_for_op(current_op)

    authed_http = httpx.Client(transport=httpx.MockTransport(handler))
    public_http = httpx.Client(transport=httpx.MockTransport(handler))

    with Gigstack(api_key="test_parity_key", http_client=authed_http, max_retries=0) as client, Gigstack(
        api_key="", http_client=public_http, max_retries=0
    ) as public_client:
        for op in OPERATIONS:
            current_op = op
            captured_requests.clear()

            target_client = client if op["auth"] == "bearer" else public_client
            resource = getattr(target_client, op["resource_snake"])
            method = getattr(resource, op["method_snake"])

            args, kwargs, expected_path = _build_call_args(op)
            result = method(*args, **kwargs)

            assert len(captured_requests) == 1, f"Expected 1 request for {op['operationId']}"
            _assert_request_and_result(op, captured_requests[0], expected_path, result)


async def test_async_all_378_operations_parity() -> None:
    current_op: dict[str, Any] = {}
    captured_requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured_requests.append(request)
        return _mock_response_for_op(current_op)

    authed_http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    public_http = httpx.AsyncClient(transport=httpx.MockTransport(handler))

    async with AsyncGigstack(
        api_key="test_parity_key", http_client=authed_http, max_retries=0
    ) as client, AsyncGigstack(api_key="", http_client=public_http, max_retries=0) as public_client:
        for op in OPERATIONS:
            current_op = op
            captured_requests.clear()

            target_client = client if op["auth"] == "bearer" else public_client
            resource = getattr(target_client, op["resource_snake"])
            method = getattr(resource, op["method_snake"])

            args, kwargs, expected_path = _build_call_args(op)
            result = await method(*args, **kwargs)

            assert len(captured_requests) == 1, f"Expected 1 request for {op['operationId']}"
            _assert_request_and_result(op, captured_requests[0], expected_path, result)


def _mock_two_page_response(op: dict[str, Any], page_num: int) -> httpx.Response:
    op_id = op["operationId"]
    style = op["pagination"]["style"]
    item = {"id": f"item_{page_num}_{op_id}"}

    if style == "next":
        if page_num == 1:
            return httpx.Response(
                200,
                json={"success": True, "data": [item], "next": f"next_{op_id}", "has_more": True, "total_results": 2},
            )
        return httpx.Response(
            200,
            json={"success": True, "data": [item], "next": None, "has_more": False, "total_results": 2},
        )
    if style == "cursor":
        if page_num == 1:
            return httpx.Response(
                200,
                json={"success": True, "data": [item], "next_cursor": f"cur_{op_id}", "has_more": True},
            )
        return httpx.Response(
            200,
            json={"success": True, "data": [item], "next_cursor": None, "has_more": False},
        )
    if style == "starting_after":
        if page_num == 1:
            return httpx.Response(
                200,
                json={"success": True, "data": [item], "next": f"after_{op_id}", "has_more": True},
            )
        return httpx.Response(
            200,
            json={"success": True, "data": [item], "next": None, "has_more": False},
        )
    # style == "page"
    return httpx.Response(
        200,
        json={"success": True, "data": [item], "found": 2, "page": page_num, "per_page": 1},
    )


def _expected_page2_query_param(op: dict[str, Any]) -> tuple[str, str]:
    op_id = op["operationId"]
    style = op["pagination"]["style"]
    if style == "next":
        return ("next", f"next_{op_id}")
    if style == "cursor":
        return ("cursor", f"cur_{op_id}")
    if style == "starting_after":
        return ("starting_after", f"after_{op_id}")
    return ("page", "2")


def test_sync_all_40_auto_paging_methods() -> None:
    current_op: dict[str, Any] = {}
    captured_requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured_requests.append(request)
        return _mock_two_page_response(current_op, len(captured_requests))

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test_parity_key", http_client=http, max_retries=0) as client:
        for op in PAGINATED_OPERATIONS:
            current_op = op
            captured_requests.clear()
            resource = getattr(client, op["resource_snake"])
            ap_method = getattr(resource, f"{op['method_snake']}_auto_paging")
            args, kwargs, _ = _build_call_args(op)
            items = list(ap_method(*args, **kwargs))

            assert len(captured_requests) == 2, f"Expected 2 pages for {op['operationId']}"
            param_key, param_val = _expected_page2_query_param(op)
            assert captured_requests[1].url.params.get(param_key) == param_val
            assert [i["id"] for i in items] == [
                f"item_1_{op['operationId']}",
                f"item_2_{op['operationId']}",
            ]


async def test_async_all_40_auto_paging_methods() -> None:
    current_op: dict[str, Any] = {}
    captured_requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured_requests.append(request)
        return _mock_two_page_response(current_op, len(captured_requests))

    http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    async with AsyncGigstack(api_key="test_parity_key", http_client=http, max_retries=0) as client:
        for op in PAGINATED_OPERATIONS:
            current_op = op
            captured_requests.clear()
            resource = getattr(client, op["resource_snake"])
            ap_method = getattr(resource, f"{op['method_snake']}_auto_paging")
            args, kwargs, _ = _build_call_args(op)
            items = [item async for item in ap_method(*args, **kwargs)]

            assert len(captured_requests) == 2, f"Expected 2 pages for {op['operationId']}"
            param_key, param_val = _expected_page2_query_param(op)
            assert captured_requests[1].url.params.get(param_key) == param_val
            assert [i["id"] for i in items] == [
                f"item_1_{op['operationId']}",
                f"item_2_{op['operationId']}",
            ]
