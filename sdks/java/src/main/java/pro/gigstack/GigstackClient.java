package pro.gigstack;

import com.google.gson.JsonObject;
import java.util.Locale;
import java.util.Map;
import java.util.regex.Pattern;

/**
 * Client of the gigstack API v2. Create only one and use it in your whole application.
 *
 * <pre>{@code
 * GigstackClient gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY
 * Page page = gigstack.clients().list(new ClientsListQuery().limit(10));
 * }</pre>
 */
public final class GigstackClient extends Resources {
    private static final Pattern BAD_PATH = Pattern.compile("[\\s?#\\\\]|%(2e|2f|5c)|(^|/)\\.\\.?(/|$)", Pattern.CASE_INSENSITIVE);

    private final Core core;

    /** Creates the client with the key in {@code GIGSTACK_API_KEY}. */
    public GigstackClient() {
        this(new GigstackOptions());
    }

    /** Creates the client with your key. */
    public GigstackClient(String apiKey) {
        this(new GigstackOptions().apiKey(apiKey));
    }

    /** Creates the client with another configuration. */
    public GigstackClient(GigstackOptions options) {
        this(new Core(options));
    }

    private GigstackClient(Core core) {
        super(core);
        this.core = core;
    }

    /** gigstack Connect: a client that acts on another team. */
    public GigstackClient withTeam(String team) {
        return new GigstackClient(core.withTeam(team));
    }

    /**
     * Calls any operation of the API and returns the whole answer, not only its {@code data}.
     *
     * @param method HTTP method
     * @param path path, for example {@code /pricing}
     * @param query filters, or {@code null}
     * @param body values, or {@code null}
     * @param options options of this call, or {@code null}
     */
    public JsonObject request(String method, String path, Map<String, ?> query, Map<String, ?> body, RequestOptions options) {
        if (!path.startsWith("/") || path.startsWith("//") || BAD_PATH.matcher(path).find()) {
            throw new GigstackException("The path must start with `/` and have no parameters; pass them in `query`.");
        }
        return core.request(new Call(method.toUpperCase(Locale.ROOT), path).query(query).body(body).keyHeader().seconds(120), options);
    }

    /** Calls any path of the API, without filters or values. */
    public JsonObject request(String method, String path) {
        return request(method, path, null, null, null);
    }
}
