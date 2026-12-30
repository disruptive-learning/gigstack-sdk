# gigstack-sdk

Official SDKs for the **gigstack API v2** — automated Mexican CFDI 4.0 invoicing, payment complements, receipts, retentions, payroll, SAT bulk downloads, and revenue automation.

## Official SDKs

| Language | Package | Install | Runtime Deps | Directory |
|---|---|---|---|---|
| **TypeScript / JavaScript** | `@gigstack/sdk` | `npm install @gigstack/sdk` | 0 (Node 18+, Bun, Deno, Edge) | [`sdks/typescript/`](./sdks/typescript/) |
| **Python** | `gigstack` | `pip install gigstack` / `uv add gigstack` | 1 (`httpx` — sync & async) | [`sdks/python/`](./sdks/python/) |
| **Go** | `github.com/disruptive-learning/gigstack-sdk/sdks/go` | `go get github.com/disruptive-learning/gigstack-sdk/sdks/go` | 0 (pure stdlib `net/http`) | [`sdks/go/`](./sdks/go/) |
| **PHP** | `gigstack/gigstack-php` | `composer require gigstack/gigstack-php` | 0 (PHP 8.1+, `ext-curl`, `ext-json`) | [`sdks/php/`](./sdks/php/) |
| **C# / .NET** | `Gigstack` | `dotnet add package Gigstack` | 0 on .NET 8+ (`System.Text.Json` on .NET Framework 4.8) | [`sdks/csharp/`](./sdks/csharp/) |
| **Java** | `pro.gigstack:gigstack-java` | Maven / Gradle | 1 (`gson`, Java 11+) | [`sdks/java/`](./sdks/java/) |

> All six official SDKs guarantee **100% API v2 parity** — **378 endpoints across 30 resource groups** — continuously enforced via automated dynamic mock-HTTP parity verification (`scripts/parity-check.mjs`).

## Quickstarts

### TypeScript / JavaScript

```ts
import { Gigstack } from "@gigstack/sdk";

const client = new Gigstack({ apiKey: process.env.GIGSTACK_API_KEY });

const clientRecord = await client.clients.create({
  name: "Acme Mexico",
  legal_name: "ACME MEXICO SA DE CV",
  tax_id: "XAXX010101000",
  tax_system: "601",
  email: "billing@acme.mx",
});

for await (const invoice of client.invoices.listIncomeAutoPaging({ limit: 50 })) {
  console.log(invoice.id);
}
```

### Python (Sync & Async)

```python
import os
from gigstack import Gigstack

with Gigstack(api_key=os.environ["GIGSTACK_API_KEY"]) as client:
    record = client.clients.create(
        {
            "name": "Acme Mexico",
            "legal_name": "ACME MEXICO SA DE CV",
            "tax_id": "XAXX010101000",
            "tax_system": "601",
            "email": "billing@acme.mx",
        }
    )

    for invoice in client.invoices.list_income_auto_paging(limit=50):
        print(invoice["id"])
```

### Go

```go
package main

import (
	"context"
	"fmt"
	"os"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func main() {
	client, err := gigstack.NewClient(gigstack.WithAPIKey(os.Getenv("GIGSTACK_API_KEY")))
	if err != nil {
		panic(err)
	}

	page, err := client.Clients.List(context.Background(), map[string]any{"limit": 20})
	if err != nil {
		panic(err)
	}
	fmt.Printf("loaded %d clients\n", len(page.Data))
}
```

### PHP

```php
<?php
use Gigstack\GigstackClient;

$client = new GigstackClient(apiKey: getenv('GIGSTACK_API_KEY'));

$page = $client->clients->list(['limit' => 20]);
foreach ($client->invoices->listIncomeAutoPaging(['limit' => 50]) as $invoice) {
    echo $invoice['id'] . PHP_EOL;
}
```

### C# / .NET

```csharp
using Gigstack;

var gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY

var page = await gigstack.Clients.ListAsync(new() { Limit = 20 });
await foreach (var invoice in gigstack.Invoices.ListIncomeAutoPagingAsync(new() { Limit = 50 }))
{
    Console.WriteLine(invoice["id"]);
}
```

### Java

```java
import com.google.gson.JsonObject;
import pro.gigstack.*;
import pro.gigstack.model.*;

GigstackClient gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY

Page page = gigstack.clients().list(new ClientsListQuery().limit(20));
for (JsonObject invoice : gigstack.invoices().listIncomeAutoPaging(new InvoicesListIncomeQuery().limit(50))) {
    System.out.println(invoice.get("id"));
}
```

## Shared Capabilities Across Every SDK

- **Full API v2 coverage:** 378 endpoints across 30 resources (invoices, clients, payments, receipts, retentions, payroll, SAT bulk download, SAT catalogs/lists, webhooks, teams, billing, integrations, OAuth 2.0, and more).
- **Live & test modes on one host:** `https://api.gigstack.io/v2` — mode is bound server-side to your API key.
- **gigstack Connect multi-team support:** Pass a default `team` or per-request `team` option (`?team=<TEAM_ID>`).
- **Typed error hierarchy:** Normalizes all 5 gigstack API v2 wire error shapes (including SAT/CFDI codes like `CFDI40143` and HTTP 200 `{ "success": false }`).
- **Safe retries:** Bounded exponential backoff with jitter + `Retry-After` on read requests (`GET`/`HEAD`) only — never blindly retries CFDI stamping or payment writes.
- **Auto-pagination:** Iterators supporting all 4 API v2 pagination contracts (`next`, `cursor`/`next_cursor`, `page`/`per_page`, `starting_after`).
- **Webhook verification:** Constant-time HMAC-SHA256 verification for both standard Svix-style (`Webhook-Id` / `Webhook-Timestamp` / `Webhook-Signature` using the full `whsec_...` secret) and legacy `X-Gigstack-Signature`.
- **Binary file downloads & multipart uploads:** Helpers for PDF/XML/ZIP downloads (base64 & raw XML) and all 8 multipart upload endpoints (CSF, FIEL, CSD, support documents, logos, platform payouts).
- **Security hardening:** HTTPS-only enforcement (HTTP localhost only), redirect blocking, and strict path-parameter encoding & traversal guards.

## Verification & Parity

```bash
# Validate canonical spec, brand hygiene, and dynamic 378/378 parity across all SDKs
node scripts/parity-check.mjs

# Run all SDK linters, typecheckers, builds, and test suites locally
./scripts/verify-all.sh
```

## Documentation & Support

- API Reference: <https://docs.gigstack.io>
- Pricing (live JSON): `GET https://api.gigstack.io/v2/pricing`
- Repository: <https://github.com/disruptive-learning/gigstack-sdk>
- Support: `support@gigstack.io`

## License

MIT — see [LICENSE](./LICENSE).
