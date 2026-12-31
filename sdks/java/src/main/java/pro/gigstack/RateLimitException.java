package pro.gigstack;

import java.time.Duration;
import java.util.Locale;
import java.util.Set;

/** 429: a limit was reached. */
public final class RateLimitException extends GigstackApiException {
    private static final long serialVersionUID = 1L;
    private static final Set<String> LASTING = Set.of("credit_limit", "test_stamp_limit", "daily_limit_exceeded");

    private final Duration retryAfter;
    private final boolean retryable;

    RateLimitException(ApiErrorInfo info) {
        super(info);
        this.retryAfter = info.retryAfter;
        this.retryable = info.code == null || !LASTING.contains(info.code.toLowerCase(Locale.ROOT));
    }

    /** How long to wait, or {@code null} if the API does not say it. */
    public Duration retryAfter() {
        return retryAfter;
    }

    /** {@code false} if waiting does not help, because a limit of the plan or of the credits was reached. */
    public boolean retryable() {
        return retryable;
    }
}
