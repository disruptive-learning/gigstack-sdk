package pro.gigstack;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParseException;
import com.google.gson.JsonParser;
import java.nio.charset.StandardCharsets;
import java.security.GeneralSecurityException;
import java.security.MessageDigest;
import java.time.Duration;
import java.time.Instant;
import java.util.Arrays;
import java.util.Base64;
import java.util.Locale;
import java.util.function.UnaryOperator;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

/** Verification of webhook signatures. */
public final class WebhookSignature {
    private WebhookSignature() {}

    /**
     * Verifies the {@code Webhook-Signature} header and returns the event. Accepts events up to 5 minutes old.
     *
     * @param rawBody body exactly as it arrived, before parsing it
     * @param header function that returns a header, for example {@code request::getHeader}
     * @param secret the complete signing secret, with its {@code whsec_} prefix
     */
    public static JsonObject verify(byte[] rawBody, UnaryOperator<String> header, String secret) {
        return verify(rawBody, header, secret, Duration.ofMinutes(5));
    }

    /** Same as {@link #verify(byte[], UnaryOperator, String)}, with another maximum age. */
    public static JsonObject verify(byte[] rawBody, UnaryOperator<String> header, String secret, Duration tolerance) {
        return verify(rawBody, header, secret, tolerance, Instant.now());
    }

    static JsonObject verify(byte[] rawBody, UnaryOperator<String> header, String secret, Duration tolerance, Instant now) {
        checkSecret(secret);
        String id = header.apply("Webhook-Id");
        String timestamp = header.apply("Webhook-Timestamp");
        String signature = header.apply("Webhook-Signature");
        if (isEmpty(id) || isEmpty(timestamp) || isEmpty(signature)) {
            throw new WebhookSignatureException("The request does not have the signature headers.");
        }
        if (!timestamp.matches("[0-9]{1,15}") || Math.abs(now.getEpochSecond() - Long.parseLong(timestamp)) > tolerance.getSeconds()) {
            throw new WebhookSignatureException("The webhook signature is outside the allowed time.");
        }
        byte[] hash = hash(secret, (id + "." + timestamp + ".").getBytes(StandardCharsets.UTF_8), rawBody);
        String expected = "v1," + Base64.getEncoder().encodeToString(hash);
        if (Arrays.stream(signature.split(" ")).noneMatch(part -> same(part, expected))) {
            throw new WebhookSignatureException("The webhook signature does not match.");
        }
        return parse(rawBody);
    }

    /**
     * Verifies the previous signature, {@code X-Gigstack-Signature}. Only old webhooks that keep their {@code secret}
     * use it, for SAT and batch events.
     */
    public static JsonObject verifyLegacy(byte[] rawBody, UnaryOperator<String> header, String secret) {
        checkSecret(secret);
        StringBuilder expected = new StringBuilder("sha256=");
        for (byte value : hash(secret, rawBody)) {
            expected.append(String.format("%02x", value));
        }
        String received = header.apply("X-Gigstack-Signature");
        if (received == null || !same(received.trim().toLowerCase(Locale.ROOT), expected.toString())) {
            throw new WebhookSignatureException("The webhook signature does not match.");
        }
        return parse(rawBody);
    }

    private static void checkSecret(String secret) {
        if (isEmpty(secret)) {
            throw new WebhookSignatureException("The signing secret of the webhook is missing.");
        }
    }

    private static boolean isEmpty(String value) {
        return value == null || value.isEmpty();
    }

    private static byte[] hash(String secret, byte[]... parts) {
        try {
            Mac mac = Mac.getInstance("HmacSHA256");
            mac.init(new SecretKeySpec(secret.getBytes(StandardCharsets.UTF_8), "HmacSHA256"));
            for (byte[] part : parts) {
                mac.update(part);
            }
            return mac.doFinal();
        } catch (GeneralSecurityException error) {
            throw new GigstackException("This Java cannot verify HMAC-SHA256 signatures.", error);
        }
    }

    /** Compares in constant time, so that it gives no clues about the right signature. */
    private static boolean same(String received, String expected) {
        return MessageDigest.isEqual(received.getBytes(StandardCharsets.UTF_8), expected.getBytes(StandardCharsets.UTF_8));
    }

    private static JsonObject parse(byte[] rawBody) {
        try {
            JsonElement event = JsonParser.parseString(new String(rawBody, StandardCharsets.UTF_8));
            if (event.isJsonObject()) {
                return event.getAsJsonObject();
            }
        } catch (JsonParseException error) {
            throw new WebhookSignatureException("The body of the webhook is not valid JSON.", error);
        }
        throw new WebhookSignatureException("The body of the webhook is not valid JSON.");
    }
}
