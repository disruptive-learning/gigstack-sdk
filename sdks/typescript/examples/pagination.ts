/**
 * Auto-pagination across next, cursor, page, and starting_after endpoints.
 *
 * Run with:
 *   GIGSTACK_API_KEY=your_key npx tsx examples/pagination.ts
 */

import { Gigstack } from "../src/index.js";

async function main() {
  const client = new Gigstack({
    apiKey: process.env.GIGSTACK_API_KEY,
  });

  // 1. `next` pagination
  let clientCount = 0;
  for await (const customer of client.clients.listAutoPaging({ limit: 50 })) {
    clientCount += 1;
    if (clientCount <= 3) {
      console.log("Client:", customer.id, customer.email);
    }
  }
  console.log("Total clients iterated:", clientCount);

  // 2. `page` pagination (SAT product catalog search)
  const satProducts = await client.satCatalogs
    .searchProductKeysAutoPaging({ q: "software", limit: 20 })
    .toArray(40);
  console.log("SAT product keys fetched:", satProducts.length);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
