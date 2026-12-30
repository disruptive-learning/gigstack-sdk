package pro.gigstack.model;

import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.Map;

/**
 * Values sent to the API. If the API accepts a field that does not have a method yet, add it by name:
 * {@code input.set("new_field", 1)}.
 *
 * @param <T> type of the values
 */
public abstract class Input<T extends Input<T>> {
    private final Map<String, Object> values = new LinkedHashMap<>();

    Input() {}

    /** Sets a field by its name in the API. */
    @SuppressWarnings("unchecked")
    public T set(String name, Object value) {
        values.put(name, value);
        return (T) this;
    }

    /** The fields that were set, with their name in the API. */
    public Map<String, Object> toMap() {
        return Collections.unmodifiableMap(values);
    }

    @Override
    public String toString() {
        return getClass().getSimpleName() + values;
    }
}
