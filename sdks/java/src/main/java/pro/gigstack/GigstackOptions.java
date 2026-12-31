package pro.gigstack;

import java.net.http.HttpClient;
import java.time.Duration;

/** Client configuration. */
public final class GigstackOptions {
    String apiKey;
    String baseUrl;
    String team;
    Duration timeout;
    int maxRetries = 2;
    HttpClient httpClient;

    /** API key. If you do not pass it, it is read from {@code GIGSTACK_API_KEY}. Public operations work without it. */
    public GigstackOptions apiKey(String value) {
        apiKey = value;
        return this;
    }

    /** If you do not pass it, it is read from {@code GIGSTACK_BASE_URL} or the public API is used. */
    public GigstackOptions baseUrl(String value) {
        baseUrl = value;
        return this;
    }

    /**
     * gigstack Connect: the team every call acts on. If you do not pass it, it is read from {@code GIGSTACK_TEAM}. To use
     * your own account, leave it unset.
     */
    public GigstackOptions team(String value) {
        team = Core.checkTeam(value);
        return this;
    }

    /**
     * Time limit per attempt. By default, a little longer than what the API may take on each operation: from 35 seconds
     * to 9 minutes, usually 65 seconds.
     */
    public GigstackOptions timeout(Duration value) {
        timeout = value;
        return this;
    }

    /** Automatic retries of reads (GET). 2 by default. */
    public GigstackOptions maxRetries(int value) {
        maxRetries = value;
        return this;
    }

    /** Your own {@link HttpClient}, for example to use a proxy. Configure it without automatic redirects. */
    public GigstackOptions httpClient(HttpClient value) {
        httpClient = value;
        return this;
    }
}
