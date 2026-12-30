package pro.gigstack;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.google.gson.JsonObject;
import java.math.BigDecimal;
import java.net.http.HttpClient;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.time.Instant;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Base64;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.function.Function;
import java.util.function.UnaryOperator;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import pro.gigstack.MockServer.Reply;
import pro.gigstack.model.ClientInput;
import pro.gigstack.model.ClientsListQuery;
import pro.gigstack.model.ClientsSearchQuery;
import pro.gigstack.model.ClientsUploadCsfBody;
import pro.gigstack.model.ClientsUploadCsfQuery;
import pro.gigstack.model.DateRange;
import pro.gigstack.model.EmbeddedClientInput;
import pro.gigstack.model.InvoiceIncomeInput;
import pro.gigstack.model.OAuth2AuthorizeQuery;
import pro.gigstack.model.OAuth2TokenBody;
import pro.gigstack.model.PaymentBatchCreateInput;
import pro.gigstack.model.PaymentsListQuery;
import pro.gigstack.model.SatListsCheckRfcQuery;

class GigstackClientTest {
    private static final String KEY = "test.key";
    private MockServer server;

    @BeforeEach
    void start() throws Exception {
        server = new MockServer();
    }

    @AfterEach
    void stop() throws Exception {
        server.close();
    }

    private GigstackOptions options() {
        return new GigstackOptions().apiKey(KEY).baseUrl(server.url());
    }

    private GigstackClient client() {
        return new GigstackClient(options());
    }

    private void reply(int status, String body) {
        server.reply = (call, n) -> new Reply().status(status).body(body);
    }

    private String lastQuery() {
        return server.calls.get(server.calls.size() - 1).query;
    }

    @Test
    void sendsJsonAndReturnsTheData() {
        reply(201, "{\"data\":{\"id\":\"client_1\"},\"message\":\"ok\"}");
        JsonObject created = client().clients().create(new ClientInput().name("Peña").email("a@b.mx").set("new_field", 1).set("empty", null));
        assertEquals("client_1", created.get("id").getAsString());
        MockServer.Seen call = server.calls.get(0);
        assertEquals("{\"name\":\"Peña\",\"email\":\"a@b.mx\",\"new_field\":1,\"empty\":null}", call.text());
        assertEquals("application/json", call.headers.get("Content-Type"));
        assertEquals("ok", client().request("POST", "/clients", null, Map.of("name", "Peña"), null).get("message").getAsString());
        // Without `data`, the whole answer comes back, so nothing is lost.
        for (String data : List.of("null", "[]", "true")) {
            reply(200, "{\"data\":" + data + ",\"message\":\"deleted\"}");
            assertEquals("deleted", client().clients().delete("c").get("message").getAsString());
        }
        reply(200, "");
        assertEquals(0, client().clients().delete("c").size());
        reply(200, "not json");
        assertTrue(assertThrows(GigstackException.class, () -> client().clients().create(new ClientInput())).getMessage().contains("did complete"));
        reply(200, "{}");
        client().users().executePasswordReset("u", "o");
        assertEquals("application/json {}", server.calls.get(server.calls.size() - 1).headers.get("Content-Type") + " " + server.calls.get(server.calls.size() - 1).text());
        client().clients().delete("c");
        assertEquals(null, server.calls.get(server.calls.size() - 1).headers.get("Content-Type"));
    }

    @Test
    void sendsNestedDataAndAmounts() {
        client().invoices().createIncome(new InvoiceIncomeInput().client(new EmbeddedClientInput().set("id", "c1")).exchangeRate(new BigDecimal("17.123456"))
                .set("items", List.of(Map.of("unit_price", new BigDecimal("1234.50")))).set("day", LocalDate.of(2026, 1, 2)).set("at", Instant.EPOCH));
        assertEquals("{\"client\":{\"id\":\"c1\"},\"exchange_rate\":17.123456,\"items\":[{\"unit_price\":1234.50}],\"day\":\"2026-01-02\",\"at\":\"1970-01-01T00:00:00Z\"}",
                server.calls.get(0).text());
        assertThrows(GigstackException.class, () -> client().clients().create(new ClientInput().set("n", Double.NaN)));
    }

    @Test
    void filters() {
        client().clients().list(new ClientsListQuery().limit(5).next(null).metadata(Map.of("external_id", "a b"))
                .created(new DateRange().gte(Instant.parse("2024-12-01T00:00:00Z")).lt(LocalDate.of(2025, 1, 1))));
        assertEquals("limit=5&metadata.external_id=a%20b&created%5Bgte%5D=1733011200000&created%5Blt%5D=2025-01-01", lastQuery());
        client().clients().search(new ClientsSearchQuery().q("ana").set("fields", List.of("name", "email")));
        assertEquals("q=ana&fields=name%2Cemail", lastQuery());
        client().satLists().checkRfc("XAXX010101000", new SatListsCheckRfcQuery().riskyOnly(true));
        assertEquals("risky_only=true", lastQuery());
    }

    @Test
    void team() {
        GigstackClient other = client().withTeam("team_2");
        other.invoices().listIncome();
        assertEquals("team=team_2", lastQuery());
        other.clients().retrieve("c", new RequestOptions().team("team_3"));
        assertEquals("team=team_3", lastQuery());
        int before = server.calls.size();
        for (org.junit.jupiter.api.function.Executable wrong : List.<org.junit.jupiter.api.function.Executable>of(
                () -> other.payroll().listReceipts(), () -> client().payroll().listReceipts(null, new RequestOptions().team("t")), () -> client().pricing().get(null, new RequestOptions().team("t")), () -> client().withTeam(null), () -> client().withTeam(" "),
                () -> new RequestOptions().team(null), () -> options().team(""), () -> other.request("GET", "/clients", Map.of("team", "team_9"), null, null))) {
            assertThrows(GigstackException.class, wrong);
        }
        assertEquals(before, server.calls.size());
        other.pricing().get();
        assertEquals("", lastQuery());
    }

    @Test
    void pagination() {
        Object[][] cases = {
            {"next=c", "\"next\":\"c\",\"without\":1", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.receipts().listAutoPaging()},
            {"page=2", "\"page\":1", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.payments().listAutoPaging(new PaymentsListQuery().metadata(Map.of("a", 1)))},
            {"next=b", "\"next\":\"b\"", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.clients().listAutoPaging(new ClientsListQuery().limit(2))},
            {"cursor=z", "\"next_cursor\":\"z\"", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.webhooks().listAutoPaging()},
            {"starting_after=z", "\"next\":\"z\"", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.satBulkDownload().listSatInvoicesAutoPaging()},
            {"page=2", "\"page\":1", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.clients().listAutoPaging(new ClientsListQuery().metadata(Map.of("a", 1)))},
            {"next=b", "\"next\":\"b\"", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.payments().listRegisterBatchItemsAutoPaging("batch")},
            {"cursor=z", "\"cursor\":\"z\"", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.billing().listHistoryAutoPaging("team")},
            {"page=2", "\"without\":1,\"total\":3,\"limit\":2,\"page\":1", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.invoices().listErrorsAutoPaging()},
            {"page=2", "\"without\":1,\"found\":3,\"per_page\":2,\"page\":1", (Function<GigstackClient, Iterable<JsonObject>>) c -> c.clients().searchAutoPaging(new ClientsSearchQuery().q("a"))},
        };
        for (Object[] test : cases) {
            server.reply = (call, n) -> new Reply().body(call.query.contains((String) test[0])
                    ? wrap(call, "{\"data\":[{\"n\":3}],\"page\":2,\"total\":3,\"found\":3,\"limit\":2,\"per_page\":2}") : wrap(call, "{\"data\":[{\"n\":1},{\"n\":2}]," + (test[1].toString().contains("without") ? "" : "\"has_more\":true,") + test[1] + "}"));
            @SuppressWarnings("unchecked")
            Iterable<JsonObject> items = ((Function<GigstackClient, Iterable<JsonObject>>) test[2]).apply(client());
            for (int round = 0; round < 2; round++) {
                List<Integer> found = new ArrayList<>();
                items.forEach(item -> found.add(item.get("n").getAsInt()));
                assertEquals(List.of(1, 2, 3), found, (String) test[0]);
            }
        }
    }

    /** In batches and in the billing history, the list and its cursor come inside `data`. */
    private static String wrap(MockServer.Seen call, String page) {
        return call.path.endsWith("/items") || call.path.contains("/billing") ? "{\"success\":true,\"data\":" + page + "}" : page;
    }

    @Test
    void incompleteListsFail() {
        for (String page : List.of("\"data\":[{}],\"has_more\":true,\"next\":null", "\"data\":[{}],\"has_more\":true,\"next\":\"same\"", "\"data\":[{}],\"has_more\":true,\"page\":1",
                "\"data\":[{}],\"has_more\":false,\"truncated\":true", "\"message\":\"odd\"", "\"data\":{}", "\"data\":[{},5]")) {
            reply(200, "{" + page + "}");
            List<JsonObject> items = new ArrayList<>();
            assertTrue(assertThrows(GigstackException.class, () -> client().services().listAutoPaging().forEach(items::add), page).getMessage().contains("incomplete"), page);
            assertEquals(page.contains("[{}"), !items.isEmpty(), page);
        }
    }

    @Test
    void stampErrorsKeepTheirDetails() {
        String body = "{\"message\":{\"error\":\"Ya existe un comprobante\",\"code\":\"INVALID_INVOICE\",\"retryable\":false,\"duplicate\":true,\"uuid\":\"0F8F\"}}";
        reply(400, body);
        ValidationException duplicate = assertThrows(ValidationException.class, () -> client().invoices().createIncome(new InvoiceIncomeInput()));
        assertEquals("400 Ya existe un comprobante", duplicate.getMessage());
        assertEquals("INVALID_INVOICE", duplicate.code());
        assertEquals("0F8F", duplicate.details().getAsJsonObject().get("uuid").getAsString());
        assertFalse(duplicate.mayHaveCompleted());
        reply(400, "{\"message\":[\"motive must be valid\"]}");
        assertTrue(assertThrows(ValidationException.class, () -> client().clients().delete("c")).getMessage().contains("motive must be valid"));
    }

    @Test
    void saysWhenAFailedWriteMayHaveCompleted() {
        Object[][] cases = {{503, "PAC_OUTCOME_UNKNOWN", true}, {503, "PAC_UNAVAILABLE", false}, {409, "STAMP_NEEDS_REVIEW", true}, {409, "idempotency_in_progress", true}, {409, "other", false}, {500, "invoice_save_error", true}, {429, "x", false}};
        for (Object[] test : cases) {
            reply((int) test[0], "{\"message\":{\"error\":\"x\",\"code\":\"" + test[1] + "\"}}");
            assertEquals(test[2], assertThrows(GigstackApiException.class, () -> client().invoices().createIncome(new InvoiceIncomeInput())).mayHaveCompleted(), test[1].toString());
        }
        reply(504, "<html>");
        assertTrue(assertThrows(ServerException.class, () -> client().invoices().createIncome(new InvoiceIncomeInput())).mayHaveCompleted());
        assertFalse(assertThrows(ServerException.class, () -> client().clients().list(null, new RequestOptions().maxRetries(0))).mayHaveCompleted());
        reply(200, "not json");
        assertTrue(assertThrows(GigstackException.class, () -> client().clients().create(new ClientInput())).mayHaveCompleted());
    }

    @Test
    void rejectsHeadersThatAreNotSafe() {
        for (String bad : Arrays.asList("", " ", "batch-001\r\nX: 1", "batch-001\n", "batch-ñ-001", "short", null)) {
            if (bad != null) {
                assertThrows(GigstackException.class, () -> client().payments().createRegisterBatch(new PaymentBatchCreateInput(), new RequestOptions().idempotencyKey(bad)));
            }
            if (!"short".equals(bad)) {
                assertThrows(GigstackException.class, () -> client().clients().list(null, new RequestOptions().header("X-Test", bad)));
            }
            assertThrows(GigstackException.class, () -> client().payments().createRegisterBatch(new PaymentBatchCreateInput(), new RequestOptions().header("idempotency-key", bad)));
        }
        assertThrows(GigstackException.class, () -> client().clients().list(null, new RequestOptions().header("with space", "x")));
        assertEquals(0, server.calls.size());
    }

    @Test
    void rejectsFiltersThatWouldBeIgnored() {
        assertThrows(GigstackException.class, () -> client().request("GET", "/clients", Map.of("ids", List.of()), null, null));
        assertThrows(GigstackException.class, () -> client().request("GET", "/clients", null, Map.of("limit", 5), null));
        assertEquals(0, server.calls.size());
        reply(400, "{\"message\":\"a\",\"message\":\"b\"}");
        assertEquals(400, assertThrows(ValidationException.class, () -> client().clients().create(new ClientInput())).status());
    }

    @Test
    void anInterruptedThreadSendsNothing() {
        Thread.currentThread().interrupt();
        assertFalse(assertThrows(GigstackConnectionException.class, () -> client().invoices().createIncome(new InvoiceIncomeInput())).mayHaveCompleted());
        assertTrue(Thread.interrupted());
        assertEquals(0, server.calls.size());
    }

    @Test
    void retriesReadsNeverWrites() {
        server.reply = (call, n) -> n < 3 ? new Reply().status(503).header("Retry-After", "0") : new Reply().body("{\"data\":\"ok\"}");
        assertEquals("ok", client().clients().retrieve("c").get("data").getAsString());
        assertEquals(3, server.calls.size());
        for (int status : new int[] {429, 500, 503}) {
            server.calls.clear();
            server.reply = (call, n) -> new Reply().status(status).header("Retry-After", "0");
            assertThrows(GigstackApiException.class, () -> client().invoices().createIncome(new InvoiceIncomeInput(), new RequestOptions().maxRetries(5)));
            assertEquals(1, server.calls.size());
        }
    }

    @Test
    void retriesAWriteOnlyWhenAskedAndSafe() {
        RequestOptions safe = new RequestOptions().idempotencyKey("batch-0001").retryWrites(true);
        for (int[] test : new int[][] {{429, 3}, {502, 3}, {503, 3}, {504, 3}, {500, 1}, {400, 1}}) {
            server.calls.clear();
            server.reply = (call, n) -> new Reply().status(test[0]).header("Retry-After", "0");
            assertThrows(GigstackApiException.class, () -> client().payments().createRegisterBatch(new PaymentBatchCreateInput(), safe));
            assertEquals(test[1], server.calls.size());
        }
        server.calls.clear();
        server.reply = (call, n) -> new Reply().drop();
        assertThrows(GigstackConnectionException.class, () -> client().payments().createRegisterBatch(new PaymentBatchCreateInput(), safe));
        assertThrows(GigstackException.class, () -> client().payments().createRegisterBatch(new PaymentBatchCreateInput(), new RequestOptions().retryWrites(true)));
        assertThrows(GigstackException.class, () -> client().invoices().createIncome(new InvoiceIncomeInput(), safe));
        assertEquals(1, server.calls.size());
    }

    @Test
    void doesNotInsistWhenTheLimitIsNotTemporary() {
        for (String code : List.of("credit_limit", "TEST_STAMP_LIMIT", "rate_limited")) {
            server.calls.clear();
            server.reply = (call, n) -> new Reply().status(429).header("Retry-After", "0").body("{\"error\":{\"code\":\"" + code + "\",\"message\":\"x\"}}");
            RateLimitException error = assertThrows(RateLimitException.class, () -> client().clients().list());
            assertEquals(code.equals("rate_limited"), error.retryable());
            assertEquals(Duration.ZERO, error.retryAfter());
            assertEquals(error.retryable() ? 3 : 1, server.calls.size());
        }
    }

    @Test
    void doesNotRepeatAWriteWhenAReusedConnectionDies() {
        server.reply = (call, n) -> n == 1 ? new Reply() : new Reply().drop();
        GigstackClient client = client();
        client.clients().list();
        GigstackConnectionException error = assertThrows(GigstackConnectionException.class, () -> client.invoices().createIncome(new InvoiceIncomeInput()));
        assertTrue(error.mayHaveCompleted());
        assertEquals(2, server.calls.size());
        assertThrows(GigstackConnectionException.class, () -> client.clients().delete("c"));
        assertEquals(3, server.calls.size());
    }

    @Test
    void doesNotWaitTooLong() {
        server.reply = (call, n) -> new Reply().status(429).header("Retry-After", "3600");
        assertThrows(RateLimitException.class, () -> client().clients().list());
        reply(404, "{}");
        assertThrows(NotFoundException.class, () -> client().clients().list());
        assertEquals(2, server.calls.size());
    }

    @Test
    void errorShapes() {
        Object[][] cases = {
            {400, "{\"error\":{\"code\":\"validation_failed\",\"message\":\"Request validation failed\",\"details\":[\"name: Missing required field\"]}}",
                ValidationException.class, "validation_failed", "400 Request validation failed (name: Missing required field)"},
            {400, "{\"message\":\"Invalid body\",\"errors\":[{\"path\":\"invoice_type\",\"message\":\"Value not in enum\"}]}",
                ValidationException.class, null, "400 Invalid body (invoice_type: Value not in enum)"},
            {401, "{\"message\":\"Jwt is missing\",\"code\":401}", AuthenticationException.class, null, "401 Jwt is missing"},
            {403, "{\"message\":\"API Key inválida\"}", PermissionException.class, null, "403 API Key inválida"},
            {409, "{\"error\":\"conflict\"}", ConflictException.class, "conflict", "409 conflict"},
            {404, "{\"error\":{\"code\":\"resource_access_failed\",\"message\":\"Error accessing service\",\"details\":\"services data not found\"}}",
                NotFoundException.class, "resource_access_failed", "404 Error accessing service (services data not found)"},
            {500, "{\"message\":\"Resource resolution failed\",\"error\":\"Internal error\"}", ServerException.class, null, "500 Resource resolution failed (Internal error)"},
            {302, "", GigstackApiException.class, null, "302 The API tried to redirect the call; it was not followed to protect the key"},
            {500, "null", ServerException.class, null, "500 The API answered with an error"},
            {502, "<html>down</html>", ServerException.class, null, "502 The API answered with an error"},
            {418, "", GigstackApiException.class, null, "418 The API answered with an error"},
        };
        for (Object[] test : cases) {
            reply((int) test[0], (String) test[1]);
            GigstackApiException error = assertThrows(GigstackApiException.class, () -> client().clients().create(new ClientInput()));
            assertEquals(test[2], error.getClass());
            assertEquals(test[0], error.status());
            assertEquals(test[3], error.code());
            assertEquals(test[4], error.getMessage());
            assertEquals(test[1], error.body());
        }
    }

    @Test
    void noAnswer() {
        server.reply = (call, n) -> new Reply().hang(600);
        GigstackClient hurried = new GigstackClient(options().timeout(Duration.ofMillis(150)).maxRetries(0));
        assertTrue(assertThrows(GigstackTimeoutException.class, () -> hurried.invoices().createIncome(new InvoiceIncomeInput())).mayHaveCompleted());
        assertFalse(assertThrows(GigstackTimeoutException.class, () -> hurried.clients().list()).mayHaveCompleted());
        assertEquals(2, server.calls.size());
        server.reply = (call, n) -> n == 3 ? new Reply().drop() : new Reply();
        client().clients().list();
    }

    @Test
    void theKeyDoesNotLeak() {
        server.reply = (call, n) -> new Reply().status(302).header("Location", server.url() + "/other");
        GigstackApiException error = assertThrows(GigstackApiException.class, () -> client().clients().list());
        assertEquals(1, server.calls.size());
        assertFalse((client().toString() + error + error.getMessage()).contains(KEY));
        reply(200, "{\"data\":[]}");
        client().clients().list(null, new RequestOptions().header("authorization", "Bearer other").header("X-One", "1"));
        MockServer.Seen call = server.calls.get(1);
        assertEquals("Bearer " + KEY, call.headers.get("Authorization"));
        assertEquals("1", call.headers.get("X-One"));
        assertThrows(GigstackException.class, () -> client().clients().list(null, new RequestOptions().header("Host", "x")));
    }

    @Test
    void configuration() {
        for (String url : List.of("http://api.gigstack.io/v2", "ftp://localhost", "nothing", "https://a:b@x.mx", "https://x.mx?a=1", "http://localhost.other.mx")) {
            assertThrows(GigstackException.class, () -> new GigstackClient(options().baseUrl(url)), url);
        }
        for (String key : List.of("a b", "a\nb")) {
            assertThrows(GigstackException.class, () -> new GigstackClient(key));
        }
        for (String key : List.of("", " ")) {
            assertTrue(assertThrows(GigstackException.class, () -> new GigstackClient(options().apiKey(key)).clients().list()).getMessage().contains("GIGSTACK_API_KEY"));
        }
        assertFalse(assertThrows(GigstackException.class, () -> new GigstackClient("key\u200bsecret")).getMessage().contains("secret"));
        for (Duration timeout : Arrays.asList(Duration.ZERO, Duration.ofSeconds(-1), Duration.ofSeconds(Long.MAX_VALUE))) {
            assertThrows(GigstackException.class, () -> new GigstackClient(options().timeout(timeout)).clients().create(new ClientInput()));
        }
        assertThrows(GigstackException.class, () -> new GigstackClient(options().httpClient(HttpClient.newBuilder().followRedirects(HttpClient.Redirect.NORMAL).build())));
        assertThrows(GigstackException.class, () -> client().clients().create(new ClientInput().set("x", java.util.Optional.of(1))));
        for (String id : Arrays.asList("", " ", ".", "..", null)) {
            assertTrue(assertThrows(GigstackException.class, () -> client().clients().retrieve(id)).getMessage().contains("identifier"));
        }
        assertEquals(0, server.calls.size());
    }

    @Test
    void files() {
        client().clients().uploadCsf(
                new ClientsUploadCsfBody().file(new FileUpload("%PDF".getBytes(StandardCharsets.UTF_8), "csf\"\r\nX: 1.pdf", "application/pdf")),
                new ClientsUploadCsfQuery().clientId("c1"));
        MockServer.Seen call = server.calls.get(0);
        String boundary = call.headers.get("Content-Type").replace("multipart/form-data; boundary=", "");
        assertEquals("--" + boundary + "\r\nContent-Disposition: form-data; name=\"file\"; filename=\"csf%22  X: 1.pdf\"\r\nContent-Type: application/pdf\r\n\r\n%PDF\r\n--"
                + boundary + "--\r\n", call.text());
        assertEquals("client_id=c1", call.query);
        server.reply = (c, n) -> {
            Reply reply = new Reply().header("Content-Type", "text/html");
            reply.body = new byte[] {1, -1};
            return reply;
        };
        BinaryFile file = client().oauth2().authorize(new OAuth2AuthorizeQuery());
        assertEquals("text/html", file.contentType());
        assertArrayEquals(new byte[] {1, -1}, file.data());
        reply(200, "{\"data\":{\"files\":[{\"content\":\"PGEvPg==\",\"type\":\"application/xml\"}]}}");
        file = client().payroll().downloadXml("r1");
        assertEquals("type=xml r1.xml application/xml 4", lastQuery() + " " + file.fileName() + " " + file.contentType() + " " + file.data().length);

        reply(200, "{\"data\":[{\"filename\":\"a.xml\",\"type\":\"application/xml\",\"content\":\"PGEvPg==\"},{\"filename\":\"a.pdf\",\"type\":\"application/pdf\",\"content\":\"JVBERg==\"}]}");
        file = client().invoices().downloadPdf("u1");
        assertEquals("file_type=pdf a.pdf application/pdf %PDF", lastQuery() + " " + file.fileName() + " " + file.contentType() + " " + new String(file.data(), StandardCharsets.UTF_8));
        assertEquals("<a/>", new String(client().retentions().downloadXml("u1").data(), StandardCharsets.UTF_8));
        reply(200, "{\"data\":{\"package_id\":\"p\",\"content\":\"AQI=\",\"content_type\":\"application/zip\",\"encoding\":\"base64\"}}");
        file = client().satBulkDownload().downloadPackageZip("p");
        assertEquals("p.zip application/zip 2", file.fileName() + " " + file.contentType() + " " + file.data().length);
        reply(200, "{\"pdf\":\"JVBERg==\"}");
        assertEquals("u1.pdf", client().satBulkDownload().downloadSatPdf("u1").fileName());
        for (String bad : List.of("{\"data\":[]}", "{\"data\":{}}", "{\"data\":[{\"filename\":\"a.xml\",\"content\":\"PGEvPg==\"}]}", "{\"data\":{\"pdf\":\"%%\"}}")) {
            reply(200, bad);
            assertThrows(GigstackException.class, () -> client().invoices().downloadPdf("u1"), bad);
        }
    }

    @Test
    void forms() {
        GigstackClient anonymous = new GigstackClient(options().apiKey(""));
        anonymous.oauth2().token(new OAuth2TokenBody().grantType("authorization_code").code("a b&c").codeVerifier(null));
        MockServer.Seen call = server.calls.get(0);
        assertEquals("application/x-www-form-urlencoded grant_type=authorization_code&code=a%20b%26c", call.headers.get("Content-Type") + " " + call.text());
    }

    @Test
    void idempotencyKey() {
        client().payments().createRegisterBatch(new PaymentBatchCreateInput(), new RequestOptions().idempotencyKey("batch-0001"));
        assertEquals("batch-0001", server.calls.get(0).headers.get("Idempotency-Key"));
        assertTrue(assertThrows(GigstackException.class, () -> client().clients().create(new ClientInput(), new RequestOptions().idempotencyKey("batch-0001")))
                .getMessage().contains("idempotency_key"));
        assertEquals(1, server.calls.size());
    }

    @Test
    void rawRequest() {
        client().withTeam("t").request("get", "/pricing", Map.of("country", "MX"), null, null);
        assertEquals("GET /v2/pricing country=MX&team=t", server.calls.get(0).method + " " + server.calls.get(0).path + " " + lastQuery());
        for (String path : List.of("pricing", "//other.com", "/a/../b", "/a?b=1", "/..", "/a b", "/%2E%2e/x")) {
            assertThrows(GigstackException.class, () -> client().request("GET", path));
        }
    }

    @Test
    void webhooks() throws Exception {
        String body = "{\"type\":\"payment.succeeded\",\"n\":\"ñ\"}";
        String secret = "whsec_abc";
        byte[] raw = body.getBytes(StandardCharsets.UTF_8);
        long now = Instant.now().getEpochSecond();
        UnaryOperator<String> good = signed(body, secret, now);
        assertEquals("ñ", WebhookSignature.verify(raw, good, secret).get("n").getAsString());
        assertInvalid(() -> WebhookSignature.verify((body + " ").getBytes(StandardCharsets.UTF_8), good, secret));
        assertInvalid(() -> WebhookSignature.verify(raw, good, "whsec_other"));
        assertInvalid(() -> WebhookSignature.verify(raw, good, ""));
        assertInvalid(() -> WebhookSignature.verify(raw, name -> null, secret));
        assertInvalid(() -> WebhookSignature.verify(raw, signed(body, secret, now - 301), secret));
        assertInvalid(() -> WebhookSignature.verify(raw, name -> name.equals("Webhook-Timestamp") ? "²" : good.apply(name), secret));
        assertInvalid(() -> WebhookSignature.verify("x".getBytes(StandardCharsets.UTF_8), signed("x", secret, now), secret));

        StringBuilder hex = new StringBuilder("sha256=");
        for (byte value : hmac(secret, body)) {
            hex.append(String.format("%02x", value));
        }
        assertEquals("ñ", WebhookSignature.verifyLegacy(raw, Map.of("X-Gigstack-Signature", hex.toString())::get, secret).get("n").getAsString());
        assertInvalid(() -> WebhookSignature.verifyLegacy(raw, name -> null, secret));
    }

    @Test
    void theVersionMatchesThePackage() throws Exception {
        assertTrue(Files.readString(Path.of("pom.xml")).replace("\r\n", "\n").contains("<artifactId>gigstack-java</artifactId>\n  <version>" + Core.VERSION + "</version>"));
    }

    private static void assertInvalid(org.junit.jupiter.api.function.Executable action) {
        assertThrows(WebhookSignatureException.class, action);
    }

    private static byte[] hmac(String secret, String text) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(secret.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
        return mac.doFinal(text.getBytes(StandardCharsets.UTF_8));
    }

    private static UnaryOperator<String> signed(String body, String secret, long timestamp) throws Exception {
        Map<String, String> headers = new TreeMap<>(String.CASE_INSENSITIVE_ORDER);
        headers.put("Webhook-Id", "msg_1");
        headers.put("Webhook-Timestamp", String.valueOf(timestamp));
        headers.put("Webhook-Signature", "v1,ñ v1," + Base64.getEncoder().encodeToString(hmac(secret, "msg_1." + timestamp + "." + body)));
        return headers::get;
    }
}
