package pro.gigstack;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonNull;
import com.google.gson.JsonObject;
import com.google.gson.JsonPrimitive;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.time.ZonedDateTime;
import java.time.temporal.TemporalAccessor;
import java.util.Arrays;
import java.util.Date;
import java.util.Map;
import pro.gigstack.model.Input;

/** Converts the input values to JSON. */
final class Json {
    static final Gson GSON = new GsonBuilder().serializeNulls().disableHtmlEscaping().create();

    private Json() {}

    /** With {@code epoch}, dates with time become a timestamp; that is how filters need them. */
    static JsonElement tree(Object value, boolean epoch) {
        if (value == null) {
            return JsonNull.INSTANCE;
        }
        if (value instanceof JsonElement) {
            return (JsonElement) value;
        }
        if (value instanceof Input) {
            return tree(((Input<?>) value).toMap(), epoch);
        }
        if (value instanceof Map) {
            JsonObject object = new JsonObject();
            for (Map.Entry<?, ?> entry : ((Map<?, ?>) value).entrySet()) {
                object.add(String.valueOf(entry.getKey()), tree(entry.getValue(), epoch));
            }
            return object;
        }
        if (value instanceof Object[]) {
            return tree(Arrays.asList((Object[]) value), epoch);
        }
        if (value instanceof Iterable) {
            JsonArray array = new JsonArray();
            for (Object item : (Iterable<?>) value) {
                array.add(tree(item, epoch));
            }
            return array;
        }
        if (value instanceof Number) {
            double number = ((Number) value).doubleValue();
            if ((value instanceof Double || value instanceof Float) && (Double.isNaN(number) || Double.isInfinite(number))) {
                throw new GigstackException("There is a number that is not valid in the values.");
            }
            return new JsonPrimitive((Number) value);
        }
        if (value instanceof Boolean) {
            return new JsonPrimitive((Boolean) value);
        }
        Instant instant = instant(value);
        if (instant != null) {
            return epoch ? new JsonPrimitive(instant.toEpochMilli()) : new JsonPrimitive(instant.toString());
        }
        if (value instanceof CharSequence || value instanceof Character || value instanceof Enum || value instanceof TemporalAccessor) {
            return new JsonPrimitive(value.toString());
        }
        if (value instanceof FileUpload) {
            throw new GigstackException("This operation does not accept files.");
        }
        try {
            return GSON.toJsonTree(value);
        } catch (RuntimeException error) {
            throw new GigstackException("There is a value that cannot be sent, of type " + value.getClass().getName() + ".", error);
        }
    }

    private static Instant instant(Object value) {
        if (value instanceof Instant) {
            return (Instant) value;
        }
        if (value instanceof OffsetDateTime) {
            return ((OffsetDateTime) value).toInstant();
        }
        if (value instanceof ZonedDateTime) {
            return ((ZonedDateTime) value).toInstant();
        }
        return value instanceof Date ? Instant.ofEpochMilli(((Date) value).getTime()) : null;
    }
}
