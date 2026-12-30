/**
 * Binary PDF/XML download helpers for invoices and payroll receipts.
 *
 * Run with:
 *   GIGSTACK_API_KEY=your_key INVOICE_ID=inv_123 npx tsx examples/binary-download.ts
 */

import { writeFile } from "node:fs/promises";
import { Gigstack } from "../src/index.js";

async function main() {
  const invoiceId = process.env.INVOICE_ID;
  if (!invoiceId) {
    console.error("Set INVOICE_ID environment variable to download files.");
    process.exit(1);
  }

  const client = new Gigstack({
    apiKey: process.env.GIGSTACK_API_KEY,
  });

  const pdf = await client.invoices.downloadPdf(invoiceId);
  await writeFile(pdf.filename, pdf.data);
  console.log(`Saved ${pdf.filename} (${pdf.data.byteLength} bytes, ${pdf.contentType})`);

  const xml = await client.invoices.downloadXml(invoiceId);
  await writeFile(xml.filename, xml.data);
  console.log(`Saved ${xml.filename} (${xml.data.byteLength} bytes, ${xml.contentType})`);

  const urls = await client.invoices.getDownloadUrls(invoiceId);
  console.log("Temporary signed download URLs:", urls);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
