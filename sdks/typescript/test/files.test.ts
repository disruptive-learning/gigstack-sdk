import { describe, expect, it } from "vitest";
import {
  Gigstack,
  buildMultipartFormData,
  decodeBase64,
  encodeBase64,
  type FetchLike,
  type FileUpload,
} from "../src/index.js";

describe("Binary file downloads & multipart uploads", () => {
  it("downloads invoice PDF, XML, and signed download URLs", async () => {
    const pdfBytes = new TextEncoder().encode("%PDF-1.7 test");
    const xmlBytes = new TextEncoder().encode("<cfdi:Comprobante/>");
    const seenUrls: URL[] = [];

    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        const u = new URL(String(url));
        seenUrls.push(u);
        if (u.searchParams.get("delivery") === "download") {
          return new Response(
            JSON.stringify({
              message: "ok",
              data: { pdf: "https://signed.example/inv_1.pdf", xml: "https://signed.example/inv_1.xml" },
            }),
            { status: 200, headers: { "content-type": "application/json" } },
          );
        }
        if (u.searchParams.get("file_type") === "pdf") {
          return new Response(
            JSON.stringify({
              message: "ok",
              data: [{ content: encodeBase64(pdfBytes), filename: "F-100.pdf", type: "application/pdf" }],
            }),
            { status: 200, headers: { "content-type": "application/json" } },
          );
        }
        return new Response(
          JSON.stringify({
            message: "ok",
            data: [{ content: encodeBase64(xmlBytes), filename: "F-100.xml", type: "application/xml" }],
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }) as FetchLike,
    });

    const pdf = await client.invoices.downloadPdf("inv_1");
    expect(pdf.filename).toBe("F-100.pdf");
    expect(pdf.contentType).toBe("application/pdf");
    expect(new TextDecoder().decode(pdf.data)).toBe("%PDF-1.7 test");

    const xml = await client.invoices.downloadXml("inv_1");
    expect(xml.filename).toBe("F-100.xml");
    expect(xml.contentType).toBe("application/xml");
    expect(new TextDecoder().decode(xml.data)).toBe("<cfdi:Comprobante/>");

    const urls = await client.invoices.getDownloadUrls("inv_1");
    expect(urls.pdf).toBe("https://signed.example/inv_1.pdf");
    expect(seenUrls[2]!.searchParams.get("delivery")).toBe("download");
  });

  it("downloads retention PDF and XML files", async () => {
    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        const ft = new URL(String(url)).searchParams.get("file_type");
        const content = encodeBase64(new TextEncoder().encode(`ret-${ft}`));
        return new Response(
          JSON.stringify({
            data: [{ content, filename: `ret_1.${ft}`, type: `application/${ft}` }],
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }) as FetchLike,
    });

    const pdf = await client.retentions.downloadPdf("ret_1");
    expect(new TextDecoder().decode(pdf.data)).toBe("ret-pdf");
    expect(pdf.filename).toBe("ret_1.pdf");

    const xml = await client.retentions.downloadXml("ret_1");
    expect(new TextDecoder().decode(xml.data)).toBe("ret-xml");
    expect(xml.filename).toBe("ret_1.xml");
  });

  it("downloads payroll XML in BOTH raw XML mode and JSON base64 mode", async () => {
    const rawXml = '<?xml version="1.0"?><cfdi:Comprobante TipoDeComprobante="N"/>';
    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        const u = new URL(String(url));
        if (u.searchParams.get("format") === "raw") {
          return new Response(rawXml, {
            status: 200,
            headers: {
              "content-type": "application/xml",
              "content-disposition": 'attachment; filename="nomina-uuid.xml"',
            },
          });
        }
        return new Response(
          JSON.stringify({
            success: true,
            data: {
              files: [
                {
                  content: encodeBase64(new TextEncoder().encode(rawXml)),
                  filename: "nomina-b64.xml",
                  type: "application/xml",
                  encoding: "base64",
                },
              ],
            },
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }) as FetchLike,
    });

    const fromRaw = await client.payroll.downloadXml("pay_1");
    expect(fromRaw.filename).toBe("nomina-uuid.xml");
    expect(new TextDecoder().decode(fromRaw.data)).toBe(rawXml);

    const fromJson = await client.payroll.downloadXml("pay_1", { format: "json" });
    expect(fromJson.filename).toBe("nomina-b64.xml");
    expect(new TextDecoder().decode(fromJson.data)).toBe(rawXml);
  });

  it("downloads SAT bulk package ZIP and SAT generated PDF (raw { pdf } without data wrapper)", async () => {
    const zipBytes = new Uint8Array([0x50, 0x4b, 0x03, 0x04]);
    const satPdfBytes = new TextEncoder().encode("%PDF-SAT");

    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        if (String(url).includes("/package/")) {
          return new Response(
            JSON.stringify({
              success: true,
              data: {
                content: encodeBase64(zipBytes),
                content_type: "application/zip",
                encoding: "base64",
              },
            }),
            { status: 200, headers: { "content-type": "application/json" } },
          );
        }
        return new Response(JSON.stringify({ pdf: encodeBase64(satPdfBytes) }), {
          status: 200,
          headers: { "content-type": "application/json" },
        });
      }) as FetchLike,
    });

    const pkg = await client.satBulkDownload.downloadPackageZip("pkg_99");
    expect(pkg.filename).toBe("pkg_99.zip");
    expect(pkg.contentType).toBe("application/zip");
    expect(Array.from(pkg.data)).toEqual([0x50, 0x4b, 0x03, 0x04]);

    const pdf = await client.satBulkDownload.downloadSatPdf("12345678-1234-1234-1234-1234567890ab");
    expect(pdf.filename).toBe("12345678-1234-1234-1234-1234567890ab.pdf");
    expect(new TextDecoder().decode(pdf.data)).toBe("%PDF-SAT");
  });

  it("builds multipart FormData with FileUpload and splits query params on clients.uploadCsf", async () => {
    let capturedUrl = "";
    let capturedForm: FormData | undefined;

    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url, init) => {
        capturedUrl = String(url);
        capturedForm = init?.body as FormData;
        return new Response(JSON.stringify({ success: true, data: { tax_id: "XAXX010101000" } }), {
          status: 200,
          headers: { "content-type": "application/json" },
        });
      }) as FetchLike,
    });

    const file: FileUpload = {
      filename: "csf.pdf",
      content: new TextEncoder().encode("%PDF-CSF"),
      contentType: "application/pdf",
    };

    const res = await client.clients.uploadCsf({ file, client_id: "cli_42" });
    expect(res.tax_id).toBe("XAXX010101000");
    expect(new URL(capturedUrl).searchParams.get("client_id")).toBe("cli_42");
    expect(capturedForm).toBeInstanceOf(FormData);
    const uploaded = capturedForm!.get("file") as File;
    expect(uploaded.name).toBe("csf.pdf");
    expect(await uploaded.text()).toBe("%PDF-CSF");
  });

  it("round-trips base64 encode/decode and builds FormData with Blob & scalar fields", () => {
    const sample = new Uint8Array([0, 1, 2, 127, 128, 255]);
    expect(Array.from(decodeBase64(encodeBase64(sample)))).toEqual(Array.from(sample));

    const form = buildMultipartFormData({
      cert: { filename: "fiel.cer", content: sample, contentType: "application/x-x509-ca-cert" },
      password: "secret",
      ignored: undefined,
    });
    expect(form.get("password")).toBe("secret");
    expect(form.get("ignored")).toBeNull();
    expect((form.get("cert") as File).name).toBe("fiel.cer");
  });
});
