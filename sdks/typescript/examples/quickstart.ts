/**
 * Quickstart: verify connectivity and list clients with @gigstack/sdk.
 *
 * Run with:
 *   GIGSTACK_API_KEY=your_key npx tsx examples/quickstart.ts
 */

import { Gigstack } from "../src/index.js";

async function main() {
  const client = new Gigstack({
    apiKey: process.env.GIGSTACK_API_KEY,
  });

  // Public health check (works with or without an API key)
  const health = await client.clients.health();
  console.log("Clients module health:", health);

  // List first 5 clients
  const page = await client.clients.list({ limit: 5 });
  console.log(`Retrieved ${page.data.length} clients (hasMore=${page.hasMore})`);
  for (const c of page.data) {
    console.log(`- ${c.id}: ${c.legal_name ?? c.name} <${c.email}>`);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
