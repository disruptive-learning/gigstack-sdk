# gigstack C# / .NET SDK

Official C# SDK for the **gigstack API v2**: all **378 operations across 30 resources**, including CFDI 4.0 invoices, payment complements, receipts, retentions, payroll and SAT downloads.

- **Package:** `Gigstack`
- **Requirements:** .NET 8 or later, or .NET Framework 4.8 (`netstandard2.0`, which adds `System.Text.Json`)
- **API reference:** [docs.gigstack.io](https://docs.gigstack.io)
- **Repository:** [github.com/disruptive-learning/gigstack-sdk](https://github.com/disruptive-learning/gigstack-sdk)

## Installation

```bash
dotnet add package Gigstack
```

Until the first release is on NuGet, clone the repository and reference `sdks/csharp/src/Gigstack/Gigstack.csproj`.

## Quickstart

Create a test key in [gigstack.pro](https://gigstack.pro/api-facturacion) and save it in the environment variable `GIGSTACK_API_KEY`. Documents issued with a test key have no fiscal validity.

```csharp
using Gigstack;

var gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY

var client = await gigstack.Clients.CreateAsync(new()
{
    Name = "Escuela Kemper Urgate",
    LegalName = "ESCUELA KEMPER URGATE",
    TaxId = "EKU9003173C9",
    TaxSystem = "601",
    Use = "G03",
    Address = new() { Country = "MEX", Zip = "42501" },
});

var invoice = await gigstack.Invoices.CreateIncomeAsync(new()
{
    Client = new() { Id = (string?)client["id"] },
    Currency = "MXN",
    Use = "G03",
    PaymentForm = "03",
    PaymentMethod = "PUE",
    Items =
    [
        new()
        {
            Description = "One hour of consulting",
            ProductKey = "80101500",
            UnitKey = "E48",
            Quantity = 1,
            UnitPrice = 1000,
            Taxes = [new() { Type = "IVA", Rate = 0.16m, Factor = "Tasa", Withholding = false, Inclusive = false }],
        },
    ],
    IdempotencyKey = "order-1042",
});

Console.WriteLine($"{invoice["uuid"]} {invoice["status"]}");
```

`CreateIncomeAsync` stamps the invoice right away. To review it first, use `CreateDraftAsync` and `StampDraftAsync`. When you update a draft, send all of its data: the API clears the fields you leave out.

The example uses C# 12. In earlier versions, write the whole type: `new[] { new InvoiceIncomeItemInput { ... } }`.

## Requests and answers

- **Methods:** one per operation, with the same names as the other gigstack SDKs. Each one links to its page in the API reference.
- **Values:** every input is a dictionary with typed properties. If the API accepts a field that has no property yet, add it by name: `new ClientInput { ["new_field"] = 1 }`.
- **Answers:** a `JsonNode` with the `data` of the answer, or the whole answer when it has no `data`.
- **Whole answer:** `RequestAsync` calls any path and returns everything, including the fields next to `data`. You need it to create a webhook, because its signing secret comes outside `data`:

```csharp
var created = await gigstack.RequestAsync("POST", "/webhooks", body: new { url = "https://example.com/gigstack", events = new[] { "invoice.created" }, version = "v2" });
var secret = (string?)created["signing_secret"];
```

## Configuration

| `GigstackOptions` | Environment variable | Default |
| --- | --- | --- |
| `ApiKey` | `GIGSTACK_API_KEY` | None. Public and OAuth 2.0 operations work without it. |
| `BaseUrl` | `GIGSTACK_BASE_URL` | `https://api.gigstack.io/v2`. Must use HTTPS, except on localhost. |
| `Team` | `GIGSTACK_TEAM` | Your own account |
| `Timeout` | | A little longer than what the API may take on each operation, usually 65 seconds |
| `MaxRetries` | | 2, only for reads |
| `HttpClient` | | A shared one, without redirects |

`RequestOptions` changes the team, the timeout, the retries or the headers of a single call. Test and live mode share the same address; your key decides the mode.

With gigstack Connect, act on another team with `gigstack.WithTeam("team_123")`. If an operation cannot act on another team, the SDK throws an error instead of using your own account.

## Lists

`ListAsync` returns one `Page`. The `AutoPaging` version goes through all of them, whatever kind of cursor the list uses:

```csharp
await foreach (var item in gigstack.Clients.ListAutoPagingAsync(new() { Created = new() { Gte = "2026-01-01" } }))
{
    Console.WriteLine(item["name"]);
}
```

If the API does not say how to continue, or says that it did not check every document, the SDK throws an error. It never cuts a list short in silence.

## Files

```csharp
var pdf = await gigstack.Invoices.DownloadPdfAsync(uuid);
File.WriteAllBytes(pdf.FileName, pdf.Data);
```

`DownloadXmlAsync` returns the XML. Retentions, payroll and SAT downloads have their own methods. To upload a file, use `FileUpload`:

```csharp
await gigstack.Clients.UploadCsfAsync(new() { File = new FileUpload(File.ReadAllBytes("csf.pdf"), "csf.pdf", "application/pdf") });
```

## Errors and retries

```csharp
try
{
    await gigstack.Invoices.CreateIncomeAsync(input);
}
catch (GigstackException error) when (error.MayHaveCompleted)
{
    // The invoice may have been stamped in spite of the error: look for it before you repeat the call.
}
catch (GigstackApiException error)
{
    Console.WriteLine($"{error.Status} {error.Code} {error.Details}");
}
```

| Exception | When |
| --- | --- |
| `ValidationException` | 400 or 422: check `Details` |
| `AuthenticationException` | 401: check the key |
| `PermissionException` | 403: check the plan, the mode and the team |
| `NotFoundException` | 404 |
| `ConflictException` | 409 |
| `LockedException` | 423: the team is frozen |
| `RateLimitException` | 429: check `RetryAfter` and `Retryable` |
| `ServerException` | 5xx |
| `GigstackTimeoutException`, `GigstackConnectionException` | There was no answer |

Reads are retried up to 2 times. Writes are never retried on their own, because that could stamp or charge twice:

- **Income invoices:** always send your own `IdempotencyKey`, such as your order number. If you repeat the call with the same one, the API does not stamp another invoice: it answers 400 with `duplicate` and the `uuid` of the existing one in `Details`.
- **Batches:** they need an `IdempotencyKey` in `RequestOptions`. With it, you can turn on `RetryWrites`.
- **Retentions, payment complements and transfers:** the API does not promise that `IdempotencyKey` avoids duplicates. Look for the document before you repeat the call.

A write that you cancel with a `CancellationToken` may also have completed.

## Webhooks

Pass the body exactly as it arrived, before parsing it:

```csharp
app.MapPost("/webhooks/gigstack", async (HttpRequest request) =>
{
    using var body = new MemoryStream();
    await request.Body.CopyToAsync(body);
    var received = WebhookSignature.Verify(body.ToArray(), name => request.Headers[name], secret);
    return Results.Ok();
});
```

`Verify` checks the `Webhook-Signature` header and rejects events older than 5 minutes. `VerifyLegacy` checks `X-Gigstack-Signature`, which only old webhooks use.

## Development

```bash
dotnet test tests
dotnet run --project examples -- quickstart
python ../../scripts/generate-csharp-java.py   # after changing spec/
```

`Models.g.cs` and `Resources.g.cs` are generated from `spec/`. Do not edit them.

gigstack is not a PAC: it stamps through a provider authorized by the SAT.

## License

MIT
