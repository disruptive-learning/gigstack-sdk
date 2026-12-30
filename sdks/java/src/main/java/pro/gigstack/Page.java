package pro.gigstack;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/** One page of a list. */
public final class Page {
    private final JsonElement raw;
    private final JsonObject root;
    private final JsonObject nested;
    private final String style;
    private final List<JsonObject> data = new ArrayList<>();
    /** The list brought something that is not an object. */
    final boolean odd;

    Page(JsonElement answer, String style) {
        this.raw = answer;
        this.style = style;
        root = object(answer);
        // Some lists come one level deeper, inside `data`.
        nested = object(root.get("data"));
        JsonArray list = null;
        for (JsonElement option : new JsonElement[] {root.get("data"), root.get("items"), nested.get("items"), nested.get("data"), answer}) {
            if (list == null && option instanceof JsonArray) {
                list = (JsonArray) option;
            }
        }
        if (list == null) {
            throw new GigstackException("The API answered without the expected list; the list is incomplete.");
        }
        boolean strange = false;
        for (JsonElement item : list) {
            if (item.isJsonObject()) {
                data.add(item.getAsJsonObject());
            } else {
                strange = true;
            }
        }
        odd = strange;
    }

    private static JsonObject object(JsonElement value) {
        return value instanceof JsonObject ? (JsonObject) value : new JsonObject();
    }

    /** Items of this page. */
    public List<JsonObject> data() {
        return Collections.unmodifiableList(data);
    }

    /** Whether there are more pages. The {@code AutoPaging} methods ask for them on their own. */
    public boolean hasMore() {
        Boolean more = flag("has_more");
        if (more != null || data.isEmpty()) {
            return Boolean.TRUE.equals(more);
        }
        if (!style.equals("page")) {
            return cursor() != null;
        }
        return found() == null || page() == null || perPage() == null || page() * perPage() < found();
    }

    /** Cursor of the next page in the lists that use {@code next} or {@code starting_after}, or {@code null}. */
    public String next() {
        return text("next");
    }

    /** Cursor of the next page in the lists that use {@code cursor}, or {@code null}. */
    public String nextCursor() {
        String cursor = text("next_cursor");
        return cursor == null && style.equals("cursor") ? text("cursor") : cursor;
    }

    /** How many items the whole list has, or {@code null} if the API does not say it. */
    public Long totalResults() {
        return number("total_results");
    }

    /** How many items a search found, or {@code null} if the API does not say it. */
    public Long found() {
        return first(number("found"), number("total"));
    }

    /** Number of this page in the lists that use page numbers, or {@code null}. */
    public Long page() {
        return number("page");
    }

    /** Items per page in the lists that use page numbers, or {@code null}. */
    public Long perPage() {
        return first(number("per_page"), number("limit"));
    }

    /** {@code true} if the API stopped before it checked every document: the list may be missing some. */
    public boolean truncated() {
        return Boolean.TRUE.equals(flag("truncated"));
    }

    /** The whole answer. */
    public JsonElement raw() {
        return raw;
    }

    String cursor() {
        return style.equals("page") ? null : style.equals("cursor") ? nextCursor() : next();
    }

    private static Long first(Long one, Long other) {
        return one != null ? one : other;
    }

    private JsonElement get(String name) {
        JsonElement value = root.get(name);
        return value != null && !value.isJsonNull() ? value : nested.get(name);
    }

    private String text(String name) {
        JsonElement value = get(name);
        return value != null && value.isJsonPrimitive() && !value.getAsString().isEmpty() ? value.getAsString() : null;
    }

    private Boolean flag(String name) {
        JsonElement value = get(name);
        return value != null && value.isJsonPrimitive() && value.getAsJsonPrimitive().isBoolean() ? value.getAsBoolean() : null;
    }

    private Long number(String name) {
        try {
            String text = text(name);
            return text == null ? null : Long.valueOf(text);
        } catch (NumberFormatException error) {
            return null;
        }
    }
}
