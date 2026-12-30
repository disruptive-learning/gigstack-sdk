"""Binary PDF/XML download and multipart upload example."""

from __future__ import annotations

import os
from pathlib import Path

from gigstack import FileUpload, Gigstack


def main() -> None:
    api_key = os.environ.get("GIGSTACK_API_KEY")
    invoice_id = os.environ.get("GIGSTACK_INVOICE_ID")
    if not api_key or not invoice_id:
        print("Set GIGSTACK_API_KEY and GIGSTACK_INVOICE_ID to run this example.")
        return

    with Gigstack(api_key=api_key) as client:
        pdf = client.invoices.download_pdf(invoice_id)
        out_path = pdf.save(Path(f"{invoice_id}.pdf"))
        print(f"Saved {len(pdf.data)} bytes to {out_path}")

        xml = client.invoices.download_xml(invoice_id)
        print(f"Downloaded XML ({len(xml.data)} bytes)")

        # Example multipart upload helper usage
        upload = FileUpload("note.txt", b"Supporting note", "text/plain")
        print("Prepared upload:", upload.filename, len(upload.content))


if __name__ == "__main__":
    main()
