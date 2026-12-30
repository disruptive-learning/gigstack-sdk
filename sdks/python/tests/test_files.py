from __future__ import annotations

import base64
from pathlib import Path

import httpx

from gigstack import AsyncGigstack, BinaryFile, FileUpload, Gigstack


def test_sync_binary_download_helpers(tmp_path: Path) -> None:
    pdf_bytes = b"%PDF-1.4 fake invoice pdf"
    xml_bytes = b'<?xml version="1.0"?><cfdi:Comprobante/>'
    zip_bytes = b"PK\x03\x04fakezip"

    def handler(req: httpx.Request) -> httpx.Response:
        path = req.url.path
        q = req.url.params

        if path == "/v2/invoices/inv_1/files" and q.get("file_type") == "pdf":
            return httpx.Response(
                200,
                json={
                    "message": "OK",
                    "data": [
                        {
                            "content": base64.b64encode(pdf_bytes).decode("ascii"),
                            "filename": "inv_1.pdf",
                            "type": "application/pdf",
                        }
                    ],
                },
            )
        if path == "/v2/invoices/inv_1/files" and q.get("file_type") == "xml":
            return httpx.Response(
                200,
                json={
                    "message": "OK",
                    "data": [
                        {
                            "content": base64.b64encode(xml_bytes).decode("ascii"),
                            "filename": "inv_1.xml",
                            "type": "application/xml",
                        }
                    ],
                },
            )
        if path == "/v2/invoices/inv_1/files" and q.get("delivery") == "download":
            return httpx.Response(
                200,
                json={"message": "OK", "data": {"pdf_url": "https://storage.example/inv_1.pdf"}},
            )
        if path == "/v2/retentions/ret_1/files" and q.get("file_type") == "pdf":
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": [
                        {
                            "content": base64.b64encode(pdf_bytes).decode("ascii"),
                            "filename": "ret_1.pdf",
                            "type": "application/pdf",
                        }
                    ],
                },
            )
        if path == "/v2/retentions/ret_1/files" and q.get("file_type") == "xml":
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": [
                        {
                            "content": base64.b64encode(xml_bytes).decode("ascii"),
                            "filename": "ret_1.xml",
                            "type": "application/xml",
                        }
                    ],
                },
            )
        if path == "/v2/payroll/receipts/pay_1/files" and q.get("format") == "raw":
            return httpx.Response(
                200,
                content=xml_bytes,
                headers={
                    "content-type": "application/xml",
                    "content-disposition": 'attachment; filename="nomina_pay_1.xml"',
                },
            )
        if path == "/v2/payroll/receipts/pay_1/files" and q.get("type") == "xml":
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": {
                        "files": [
                            {
                                "content": base64.b64encode(xml_bytes).decode("ascii"),
                                "filename": "nomina_b64.xml",
                                "type": "application/xml",
                                "encoding": "base64",
                            }
                        ]
                    },
                },
            )
        if path == "/v2/invoices/download/package/pkg_1":
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "data": {
                        "content": base64.b64encode(zip_bytes).decode("ascii"),
                        "content_type": "application/zip",
                        "filename": "pkg_1.zip",
                    },
                },
            )
        if path == "/v2/invoices/sat/uuid_1/pdf":
            return httpx.Response(
                200,
                json={"pdf": base64.b64encode(pdf_bytes).decode("ascii")},
            )
        raise AssertionError(f"Unexpected request: {req.method} {req.url}")

    http = httpx.Client(transport=httpx.MockTransport(handler))
    with Gigstack(api_key="test", http_client=http) as client:
        inv_pdf = client.invoices.download_pdf("inv_1")
        assert isinstance(inv_pdf, BinaryFile)
        assert inv_pdf.data == pdf_bytes
        assert inv_pdf.filename == "inv_1.pdf"
        saved = inv_pdf.save(tmp_path / "out.pdf")
        assert saved.read_bytes() == pdf_bytes

        inv_xml = client.invoices.download_xml("inv_1")
        assert inv_xml.data == xml_bytes
        assert inv_xml.content_type == "application/xml"

        urls = client.invoices.get_download_urls("inv_1")
        assert urls["pdf_url"] == "https://storage.example/inv_1.pdf"

        assert client.retentions.download_pdf("ret_1").data == pdf_bytes
        assert client.retentions.download_xml("ret_1").data == xml_bytes

        raw_xml = client.payroll.download_xml("pay_1", raw=True)
        assert raw_xml.data == xml_bytes
        assert raw_xml.filename == "nomina_pay_1.xml"

        b64_xml = client.payroll.download_xml("pay_1", raw=False)
        assert b64_xml.data == xml_bytes
        assert b64_xml.filename == "nomina_b64.xml"

        pkg_zip = client.sat_bulk_download.download_package_zip("pkg_1")
        assert pkg_zip.data == zip_bytes
        assert pkg_zip.filename == "pkg_1.zip"

        sat_pdf = client.sat_bulk_download.download_sat_pdf("uuid_1")
        assert sat_pdf.data == pdf_bytes
        assert sat_pdf.filename == "uuid_1.pdf"


async def test_async_binary_downloads_and_multipart_uploads() -> None:
    seen: list[httpx.Request] = []
    pdf_bytes = b"%PDF-1.4 async"
    xml_bytes = b"<cfdi/>"

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append(req)
        if req.url.path == "/v2/invoices/inv_a/files":
            return httpx.Response(
                200,
                json={"data": [{"content": base64.b64encode(pdf_bytes).decode("ascii"), "filename": "a.pdf"}]},
            )
        if req.url.path == "/v2/payroll/receipts/pay_a/files":
            return httpx.Response(
                200,
                content=xml_bytes,
                headers={"content-type": "application/xml"},
            )
        if req.url.path == "/v2/invoices/sat/uuid_a/pdf":
            return httpx.Response(200, json={"pdf": base64.b64encode(pdf_bytes).decode("ascii")})
        return httpx.Response(200, json={"success": True, "data": {"uploaded": True}})

    http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    async with AsyncGigstack(api_key="test", http_client=http) as client:
        assert (await client.invoices.download_pdf("inv_a")).data == pdf_bytes
        assert (await client.payroll.download_xml("pay_a")).data == xml_bytes
        assert (await client.sat_bulk_download.download_sat_pdf("uuid_a")).data == pdf_bytes

        # Multipart upload with FileUpload and form fields
        res = await client.clients.upload_support_document(
            "cli_1",
            file=FileUpload("csf.pdf", pdf_bytes, "application/pdf"),
            document_type="csf",
            name="CSF 2026",
        )
        assert res == {"uploaded": True}
        upload_req = seen[-1]
        assert upload_req.headers["content-type"].startswith("multipart/form-data; boundary=")
        body_bytes = upload_req.content
        assert b'name="documentType"' in body_bytes
        assert b"csf" in body_bytes
        assert b'filename="csf.pdf"' in body_bytes
        assert pdf_bytes in body_bytes

        # Multipart upload with raw bytes + keyPass field
        await client.teams.connect_sat(
            "team_1",
            cert=b"CERT_RAW",
            key=b"KEY_RAW",
            key_pass="my_csd_pass",
        )
        sat_req = seen[-1]
        assert b'name="keyPass"' in sat_req.content
        assert b"my_csd_pass" in sat_req.content
        assert b"CERT_RAW" in sat_req.content
        assert b"KEY_RAW" in sat_req.content
