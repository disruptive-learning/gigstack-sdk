/**
 * Invoicing: create a client and stamp a CFDI 4.0 income invoice with idempotency.
 *
 * Run with:
 *   GIGSTACK_API_KEY=your_test_key npx tsx examples/invoicing.ts
 */

import { Gigstack, ValidationError } from "../src/index.js";

async function main() {
  const client = new Gigstack({
    apiKey: process.env.GIGSTACK_API_KEY,
    timeoutMs: 120_000,
  });

  try {
    const customer = await client.clients.create({
      name: "Demo Client",
      legal_name: "PUBLICO EN GENERAL",
      email: "billing@example.com",
      tax_id: "XAXX010101000",
      tax_system: "616",
      use: "S01",
      address: { zip: "06600", country: "MEX" },
    });

    const invoice = await client.invoices.createIncome({
      client: customer.id,
      currency: "MXN",
      use: "S01",
      payment_form: "03",
      payment_method: "PUE",
      idempotency_key: `example_inv_${Date.now()}`,
      items: [
        {
          description: "Consulting Services",
          product_key: "80101500",
          unit_key: "E48",
          quantity: 1,
          unit_price: 1000,
          taxes: [{ type: "IVA", rate: 0.16 }],
        },
      ],
    });

    console.log("Invoice stamped:", { uuid: invoice.uuid, total: invoice.total });
  } catch (err) {
    if (err instanceof ValidationError) {
      console.error("Validation error:", err.code, err.message, err.details);
      process.exit(1);
    }
    throw err;
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
