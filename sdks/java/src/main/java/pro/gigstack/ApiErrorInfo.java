package pro.gigstack;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParseException;
import com.google.gson.JsonParser;
import com.google.gson.JsonPrimitive;
import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;

/** The errors of the API come in several shapes; here they become one. */
final class ApiErrorInfo {
    final int status;
    final String message;
    final String code;
    final JsonElement details;
    final String body;
    final String requestId;
    final Duration retryAfter;
    final boolean mayHaveCompleted;
    private static final Set<String> UNCLEAR = Set.of("STAMP_NEEDS_REVIEW", "PAC_OUTCOME_UNKNOWN", "idempotency_in_progress");

    private ApiErrorInfo(int status, String message, String code, JsonElement details, String body, String requestId, Duration retryAfter,
            boolean mayHaveCompleted) {
        this.status = status;
        this.message = message;
        this.code = code;
        this.details = details;
        this.body = body;
        this.requestId = requestId;
        this.retryAfter = retryAfter;
        this.mayHaveCompleted = mayHaveCompleted;
    }

    static GigstackApiException exception(int status, String body, String requestId, Duration retryAfter, boolean write) {
        ApiErrorInfo info = parse(status, body, requestId, retryAfter, write);
        switch (status) {
            case 400:
            case 422:
                return new ValidationException(info);
            case 401:
                return new AuthenticationException(info);
            case 403:
                return new PermissionException(info);
            case 404:
                return new NotFoundException(info);
            case 409:
                return new ConflictException(info);
            case 423:
                return new LockedException(info);
            case 429:
                return new RateLimitException(info);
            default:
                return status >= 500 ? new ServerException(info) : new GigstackApiException(info);
        }
    }

    private static ApiErrorInfo parse(int status, String body, String requestId, Duration retryAfter, boolean write) {
        JsonObject root = new JsonObject();
        try {
            JsonElement parsed = JsonParser.parseString(body);
            if (parsed.isJsonObject()) {
                root = parsed.getAsJsonObject();
            }
        } catch (JsonParseException error) {
            // The answer is not JSON, for example an error page of the server.
        }
        // Rejected stamps come inside `message`, as an object.
        JsonElement error = root.get("error");
        JsonElement message = root.get("message");
        boolean structured = message != null && (message.isJsonObject() || message.isJsonArray());
        JsonObject inner = error instanceof JsonObject ? (JsonObject) error : message instanceof JsonObject ? (JsonObject) message : new JsonObject();
        String label = text(error);
        String description = text(root.get("error_description"));
        String reason = firstText(inner.get("message"), message, inner.get("error"), root.get("error_description"), error);
        if (reason == null) {
            reason = status >= 300 && status < 400 ? "The API tried to redirect the call; it was not followed to protect the key" : "The API answered with an error";
        }
        String code = firstText(inner.get("code"));
        if (code == null && inner.get("code") instanceof JsonPrimitive && inner.getAsJsonPrimitive("code").isNumber()) {
            code = inner.get("code").getAsString();
        }
        if (code == null) {
            code = label != null && label.matches("[A-Za-z0-9_.:-]+") ? label : text(root.get("code"));
        }
        JsonElement details = first(inner.get("details"), root.get("errors"), root.get("details"), structured ? message : null,
                label != null ? root.get("data") : null, reason.equals(description) ? null : root.get("error_description"));
        String summary = text(details);
        if (details != null && details.isJsonArray()) {
            summary = describe(details.getAsJsonArray());
        } else if (summary == null && !reason.equals(label) && !String.valueOf(code).equals(label)) {
            summary = label;
        }
        String text = status + " " + reason + (summary == null || summary.isEmpty() ? "" : " (" + summary + ")");
        boolean unclear = UNCLEAR.contains(code == null ? "" : code) || status < 400 || (status >= 500 && !"PAC_UNAVAILABLE".equals(code));
        return new ApiErrorInfo(status, text, code, details, body, requestId, retryAfter, write && unclear);
    }

    private static String describe(JsonArray items) {
        List<String> lines = new ArrayList<>();
        for (JsonElement item : items) {
            String line = text(item);
            if (item.isJsonObject()) {
                String path = text(item.getAsJsonObject().get("path"));
                String message = text(item.getAsJsonObject().get("message"));
                line = path == null || message == null ? firstText(item.getAsJsonObject().get("path"), item.getAsJsonObject().get("message")) : path + ": " + message;
            }
            if (line != null && lines.size() < 5) {
                lines.add(line);
            }
        }
        return String.join("; ", lines);
    }

    private static JsonElement first(JsonElement... options) {
        for (JsonElement option : options) {
            if (option != null && !option.isJsonNull()) {
                return option;
            }
        }
        return null;
    }

    private static String firstText(JsonElement... options) {
        for (JsonElement option : options) {
            if (text(option) != null) {
                return text(option);
            }
        }
        return null;
    }

    private static String text(JsonElement value) {
        boolean isText = value != null && value.isJsonPrimitive() && value.getAsJsonPrimitive().isString();
        return isText && !value.getAsString().isEmpty() ? value.getAsString() : null;
    }
}
