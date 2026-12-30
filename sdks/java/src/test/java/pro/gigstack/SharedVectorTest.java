package pro.gigstack;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.function.Executable;
import pro.gigstack.MockServer.Reply;
import pro.gigstack.model.InvoiceIncomeInput;
import pro.gigstack.model.InvoiceBatchCreateInput;

/** The cases every SDK shares, in {@code spec/test-vectors.json}. */
class SharedVectorTest {
    private MockServer server;
    private JsonObject vectors;

    @BeforeEach
    void start() throws Exception {
        server = new MockServer();
        vectors = ParityTest.spec("test-vectors.json");
    }

    @AfterEach
    void stop() throws Exception {
        server.close();
    }

    private GigstackClient client() {
        return new GigstackClient(new GigstackOptions().apiKey("key").baseUrl(server.url()).maxRetries(0));
    }

    @Test
    void errors() {
        for (JsonElement item : vectors.getAsJsonArray("error_shapes")) {
            JsonObject vector = item.getAsJsonObject();
            int status = vector.get("status").getAsInt();
            server.reply = (call, n) -> new Reply().status(status).body(vector.get("body").toString());
            GigstackApiException error = assertThrows(GigstackApiException.class, () -> client().invoices().createIncome(new InvoiceIncomeInput()));
            String name = vector.get("expected_class").getAsString();
            assertEquals(name.equals("ApiError") ? "GigstackApiException" : name.replace("Error", "Exception"), error.getClass().getSimpleName());
            assertEquals(status, error.status());
            JsonElement code = vector.get("expected_code");
            assertEquals(code == null || code.isJsonNull() ? null : code.getAsString(), error.code());
            if (vector.has("expected_message_contains")) {
                assertTrue(error.getMessage().contains(vector.get("expected_message_contains").getAsString()), error.getMessage());
            }
            if (vector.has("expected_retryable")) {
                assertEquals(vector.get("expected_retryable").getAsBoolean(), ((RateLimitException) error).retryable());
            }
            assertEquals(status == 200, error.mayHaveCompleted());
        }
    }

    @Test
    void security() {
        for (String id : texts("invalid_path_params")) {
            assertThrows(GigstackException.class, () -> client().clients().retrieve(id), id);
        }
        for (String url : texts("invalid_base_urls")) {
            assertThrows(GigstackException.class, () -> new GigstackClient(new GigstackOptions().apiKey("key").baseUrl(url)), url);
        }
        for (String url : texts("valid_base_urls")) {
            assertEquals("GigstackClient", new GigstackClient(new GigstackOptions().apiKey("key").baseUrl(url)).getClass().getSimpleName());
        }
        for (String key : texts("invalid_idempotency_keys")) {
            assertThrows(GigstackException.class, () -> client().invoices().createIncomeBatch(new InvoiceBatchCreateInput(), new RequestOptions().idempotencyKey(key)), key);
        }
        assertEquals(0, server.calls.size());
        for (String key : texts("valid_idempotency_keys")) {
            client().invoices().createIncomeBatch(new InvoiceBatchCreateInput(), new RequestOptions().idempotencyKey(key));
            assertEquals(key, server.calls.get(server.calls.size() - 1).headers.get("Idempotency-Key"));
        }
    }

    private List<String> texts(String name) {
        List<String> out = new ArrayList<>();
        vectors.getAsJsonObject("security").getAsJsonArray(name).forEach(item -> out.add(item.getAsString()));
        return out;
    }

    @Test
    void webhooks() {
        JsonObject standard = vectors.getAsJsonObject("webhooks").getAsJsonObject("scheme_a_standard");
        String[][] cases = {
            {"expected_signature", "valid_now", "invoice.created"}, {"rotated_signature_header", "valid_now", "invoice.created"},
            {"invalid_signature", "valid_now", null}, {"expected_signature", "expired_now", null},
        };
        for (String[] test : cases) {
            Executable verify = () -> assertEquals("invoice.created", WebhookSignature.verify(
                    standard.get("payload").getAsString().getBytes(StandardCharsets.UTF_8),
                    name -> name.equals("Webhook-Signature") ? standard.get(test[0]).getAsString() : standard.getAsJsonObject("headers").get(name).getAsString(),
                    standard.get("secret").getAsString(), Duration.ofMinutes(5), Instant.ofEpochSecond(standard.get(test[1]).getAsLong())).get("type").getAsString());
            if (test[2] == null) {
                assertThrows(WebhookSignatureException.class, verify);
            } else {
                org.junit.jupiter.api.Assertions.assertDoesNotThrow(verify);
            }
        }

        JsonObject legacy = vectors.getAsJsonObject("webhooks").getAsJsonObject("scheme_b_legacy");
        byte[] payload = legacy.get("payload").getAsString().getBytes(StandardCharsets.UTF_8);
        String secret = legacy.get("secret").getAsString();
        assertEquals("sat.invoice.synced", WebhookSignature.verifyLegacy(payload, name -> legacy.get("expected_signature").getAsString(), secret).get("event").getAsString());
        assertThrows(WebhookSignatureException.class, () -> WebhookSignature.verifyLegacy(payload, name -> legacy.get("invalid_signature").getAsString(), secret));
    }
}
