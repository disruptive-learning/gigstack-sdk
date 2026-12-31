# gigstack Java SDK

Official Java SDK for the **gigstack API v2**: all **378 operations across 30 resources**, including CFDI 4.0 invoices, payment complements, receipts, retentions, payroll and SAT downloads.

- **Package:** `pro.gigstack:gigstack-java`
- **Requirements:** Java 11 or later. Its only dependency is Gson.
- **API reference:** [docs.gigstack.io](https://docs.gigstack.io)
- **Repository:** [github.com/disruptive-learning/gigstack-sdk](https://github.com/disruptive-learning/gigstack-sdk)

## Installation

The package is in gigstack's own Maven repository, so add the repository and the dependency to your `pom.xml`:

```xml
<repositories>
  <repository>
    <id>gigstack</id>
    <url>https://raw.githubusercontent.com/disruptive-learning/gigstack-sdk/maven</url>
  </repository>
</repositories>

<dependencies>
  <dependency>
    <groupId>pro.gigstack</groupId>
    <artifactId>gigstack-java</artifactId>
    <version>0.1.0</version>
  </dependency>
</dependencies>
```

With Gradle (Kotlin):

```kotlin
repositories {
    mavenCentral()
    maven("https://raw.githubusercontent.com/disruptive-learning/gigstack-sdk/maven")
}

dependencies {
    implementation("pro.gigstack:gigstack-java:0.1.0")
}
```

## Quickstart

Create a test key in [gigstack.pro](https://gigstack.pro/api-facturacion) and save it in the environment variable `GIGSTACK_API_KEY`. Documents issued with a test key have no fiscal validity.

```java
import com.google.gson.JsonObject;
import java.math.BigDecimal;
import pro.gigstack.GigstackClient;
import pro.gigstack.model.*;

GigstackClient gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY

JsonObject client = gigstack.clients().create(new ClientInput()
        .name("Escuela Kemper Urgate")
        .legalName("ESCUELA KEMPER URGATE")
        .taxId("EKU9003173C9")
        .taxSystem("601")
        .use("G03")
        .address(new ClientInputAddress().country("MEX").zip("42501")));

JsonObject invoice = gigstack.invoices().createIncome(new InvoiceIncomeInput()
        .client(new EmbeddedClientInput().id(client.get("id").getAsString()))
        .currency("MXN")
        .use("G03")
        .paymentForm("03")
        .paymentMethod("PUE")
        .items(new InvoiceIncomeItemInput()
                .description("One hour of consulting")
                .productKey("80101500")
                .unitKey("E48")
                .quantity(1)
                .unitPrice(1000)
                .taxes(new InvoiceIncomeItemInputTaxes()
                        .type("IVA").rate(new BigDecimal("0.16")).factor("Tasa").withholding(false).inclusive(false)))
        .idempotencyKey("order-1042"));

System.out.println(invoice.get("uuid").getAsString());
```

`createIncome` stamps the invoice right away. To review it first, use `createDraft` and `stampDraft`. When you update a draft, send all of its data: the API clears the fields you leave out.

## Requests and answers

- **Methods:** one per operation, with the same names as the other gigstack SDKs. Each one links to its page in the API reference.
- **Values:** if the API accepts a field that has no method yet, add it by name: `new ClientInput().set("new_field", 1)`.
- **Answers:** a `JsonObject` with the `data` of the answer, or the whole answer when it has no `data`.
- **Whole answer:** `request` calls any path and returns everything, including the fields next to `data`. You need it to create a webhook, because its signing secret comes outside `data`:

```java
JsonObject created = gigstack.request("POST", "/webhooks", null,
        Map.of("url", "https://example.com/gigstack", "events", List.of("invoice.created"), "version", "v2"), null);
String secret = created.get("signing_secret").getAsString();
```

## Configuration

| `GigstackOptions` | Environment variable | Default |
| --- | --- | --- |
| `apiKey` | `GIGSTACK_API_KEY` | None. Public and OAuth 2.0 operations work without it. |
| `baseUrl` | `GIGSTACK_BASE_URL` | `https://api.gigstack.io/v2`. Must use HTTPS, except on localhost. |
| `team` | `GIGSTACK_TEAM` | Your own account |
| `timeout` | | A little longer than what the API may take on each operation, usually 65 seconds |
| `maxRetries` | | 2, only for reads |
| `httpClient` | | A shared one, without redirects |

`RequestOptions` changes the team, the timeout, the retries or the headers of a single call. Test and live mode share the same address; your key decides the mode.

With gigstack Connect, act on another team with `gigstack.withTeam("team_123")`. If an operation cannot act on another team, the SDK throws an error instead of using your own account.

## Lists

`list` returns one `Page`. The `AutoPaging` version goes through all of them, whatever kind of cursor the list uses:

```java
for (JsonObject item : gigstack.clients().listAutoPaging(new ClientsListQuery().created(new DateRange().gte("2026-01-01")))) {
    System.out.println(item.get("name"));
}
```

If the API does not say how to continue, or says that it did not check every document, the SDK throws an error. It never cuts a list short in silence.

## Files

```java
BinaryFile pdf = gigstack.invoices().downloadPdf(uuid);
Files.write(Path.of(pdf.fileName()), pdf.data());
```

`downloadXml` returns the XML. Retentions, payroll and SAT downloads have their own methods. To upload a file, use `FileUpload`:

```java
gigstack.clients().uploadCsf(new ClientsUploadCsfBody()
        .file(new FileUpload(Files.readAllBytes(Path.of("csf.pdf")), "csf.pdf", "application/pdf")));
```

## Errors and retries

```java
try {
    gigstack.invoices().createIncome(input);
} catch (GigstackException error) {
    if (error.mayHaveCompleted()) {
        // The invoice may have been stamped in spite of the error: look for it before you repeat the call.
    } else if (error instanceof GigstackApiException) {
        GigstackApiException answer = (GigstackApiException) error;
        System.out.println(answer.status() + " " + answer.code() + " " + answer.details());
    }
}
```

| Exception | When |
| --- | --- |
| `ValidationException` | 400 or 422: check `details()` |
| `AuthenticationException` | 401: check the key |
| `PermissionException` | 403: check the plan, the mode and the team |
| `NotFoundException` | 404 |
| `ConflictException` | 409 |
| `LockedException` | 423: the team is frozen |
| `RateLimitException` | 429: check `retryAfter()` and `retryable()` |
| `ServerException` | 5xx |
| `GigstackTimeoutException`, `GigstackConnectionException` | There was no answer |

Reads are retried up to 2 times. Writes are never retried on their own, because that could stamp or charge twice:

- **Income invoices:** always send your own `idempotencyKey`, such as your order number. If you repeat the call with the same one, the API does not stamp another invoice: it answers 400 with `duplicate` and the `uuid` of the existing one in `details()`.
- **Batches:** they need an `idempotencyKey` in `RequestOptions`. With it, you can turn on `retryWrites`.
- **Retentions, payment complements and transfers:** the API does not promise that `idempotencyKey` avoids duplicates. Look for the document before you repeat the call.

## Webhooks

Pass the body exactly as it arrived, before parsing it. For example, in a servlet:

```java
byte[] body = request.getInputStream().readAllBytes();
JsonObject event = WebhookSignature.verify(body, request::getHeader, secret);
```

`verify` checks the `Webhook-Signature` header and rejects events older than 5 minutes. `verifyLegacy` checks `X-Gigstack-Signature`, which only old webhooks use.

## Development

```bash
mvn verify                                     # also compiles examples/
python ../../scripts/generate-csharp-java.py   # after changing spec/
```

The `*Resource.java` files, `Resources.java` and the classes in `model/`, except `Input.java`, are generated from `spec/`. Do not edit them.

gigstack is not a PAC: it stamps through a provider authorized by the SAT.

## License

MIT
