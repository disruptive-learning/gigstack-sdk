package pro.gigstack;

import java.time.Duration;
import java.util.LinkedHashMap;
import java.util.Map;

/** Options of a single call. */
public final class RequestOptions {
    String team;
    Duration timeout;
    Integer maxRetries;
    String idempotencyKey;
    boolean retryWrites;
    final Map<String, String> headers = new LinkedHashMap<>();

    /** gigstack Connect: the team this call acts on. To use your own account, leave it unset. */
    public RequestOptions team(String value) {
        team = Core.checkTeam(value);
        return this;
    }

    /** Time limit per attempt. */
    public RequestOptions timeout(Duration value) {
        timeout = value;
        return this;
    }

    /** Automatic retries of this call. */
    public RequestOptions maxRetries(int value) {
        maxRetries = value;
        return this;
    }

    /** Extra header. */
    public RequestOptions header(String name, String value) {
        headers.put(name, value);
        return this;
    }

    /** Unique identifier of the operation. Only for the operations that read the {@code Idempotency-Key} header. */
    public RequestOptions idempotencyKey(String value) {
        idempotencyKey = value;
        return this;
    }

    /** Also retry this write when the API is busy or unavailable (429, 502, 503, 504). Needs {@link #idempotencyKey(String)}. */
    public RequestOptions retryWrites(boolean value) {
        retryWrites = value;
        return this;
    }
}
