package pro.gigstack;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParseException;
import com.google.gson.JsonParser;
import com.google.gson.JsonPrimitive;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.DateTimeException;
import java.time.Duration;
import java.time.Instant;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Deque;
import java.util.HashSet;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.NoSuchElementException;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.ThreadLocalRandom;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;
import java.util.regex.Pattern;
import java.util.stream.Collectors;
import pro.gigstack.model.Input;

/** Connection with the API: authentication, retries, errors and pagination. */
final class Core {
    static final String VERSION = "0.1.0";
    static final String DEFAULT_BASE_URL = "https://api.gigstack.io/v2";
    private static final Duration MAX_WAIT = Duration.ofSeconds(30);
    private static final List<String> REQUEST_IDS = List.of("X-Request-Id", "X-Correlation-Id", "X-Cloud-Trace-Context");
    private static final Pattern BAD_SEGMENT = Pattern.compile("[\\x00-\\x1f\\x7f/\\\\?#]|%(2e|2f|5c)", Pattern.CASE_INSENSITIVE);
    private static final Pattern IDEMPOTENCY_KEY = Pattern.compile("[A-Za-z0-9._:-]{8,128}");

    private final String apiKey;
    private final String baseUrl;
    private final String team;
    private final Duration timeout;
    private final int maxRetries;
    private final HttpClient http;

    /**
     * Created the first time it is used. No redirects: the key only travels to the configured server. HTTP/1.1, because
     * with HTTP/2 Java fails when it goes over the limit of simultaneous calls of a connection.
     */
    private static final class Shared {
        static final HttpClient CLIENT = HttpClient.newBuilder().version(HttpClient.Version.HTTP_1_1).followRedirects(HttpClient.Redirect.NEVER).build();
    }

    Core(GigstackOptions options) {
        this(
                checkKey(options.apiKey != null ? options.apiKey : System.getenv("GIGSTACK_API_KEY")),
                checkBaseUrl(options.baseUrl != null ? options.baseUrl : setting("GIGSTACK_BASE_URL")),
                options.team != null ? options.team : setting("GIGSTACK_TEAM"),
                options.timeout,
                options.maxRetries,
                checkClient(options.httpClient));
    }

    private Core(String apiKey, String baseUrl, String team, Duration timeout, int maxRetries, HttpClient http) {
        this.apiKey = apiKey;
        this.baseUrl = baseUrl;
        this.team = team;
        this.timeout = timeout;
        this.maxRetries = maxRetries;
        this.http = http;
    }

    Core withTeam(String other) {
        return new Core(apiKey, baseUrl, checkTeam(other), timeout, maxRetries, http);
    }

    /** An empty team would silently make the call act on your own account. */
    static String checkTeam(String team) {
        if (team == null || team.isBlank()) {
            throw new GigstackException("The team is empty. To use your own account, leave it unset.");
        }
        return team;
    }

    private static String setting(String name) {
        String value = System.getenv(name);
        return value == null || value.isBlank() ? null : value.trim();
    }

    private static HttpClient checkClient(HttpClient client) {
        if (client != null && client.followRedirects() != HttpClient.Redirect.NEVER) {
            throw new GigstackException("Create your HttpClient without automatic redirects (Redirect.NEVER): they could repeat an invoice on another server.");
        }
        return client != null ? client : Shared.CLIENT;
    }

    private static long millis(Duration timeout) {
        try {
            if (timeout.toMillis() > 0) {
                return timeout.toMillis();
            }
        } catch (ArithmeticException tooLong) {
            // Falls through to the same error.
        }
        throw new GigstackException("`timeout` must be greater than zero.");
    }

    /** The {@code data} of the answer, or the whole answer when it has none. */
    JsonObject data(Call call, RequestOptions options) {
        JsonObject answer = request(call, options);
        return answer.get("data") instanceof JsonObject ? answer.getAsJsonObject("data") : answer;
    }

    /** Same, for the operations whose {@code data} is not an object. */
    JsonElement anyData(Call call, RequestOptions options) {
        JsonElement answer = answer(call, options);
        JsonElement data = answer.isJsonObject() ? answer.getAsJsonObject().get("data") : null;
        return data != null && !data.isJsonNull() ? data : answer;
    }

    Page page(Call call, String style, RequestOptions options) {
        Page page = new Page(answer(call, options), style);
        if (page.odd) {
            throw new GigstackException("The list has an item that is not an object; the list is incomplete.");
        }
        return page;
    }

    /** The whole answer. */
    JsonObject request(Call call, RequestOptions options) {
        JsonElement answer = answer(call, options);
        if (!answer.isJsonObject()) {
            throw new GigstackException(unreadable(call), !call.read, null);
        }
        return answer.getAsJsonObject();
    }

    private JsonElement answer(Call call, RequestOptions options) {
        byte[] data = download(call, options).data();
        if (data.length == 0) {
            return new JsonObject();
        }
        String text = new String(data, StandardCharsets.UTF_8);
        JsonElement answer;
        try {
            answer = JsonParser.parseString(text.startsWith("\ufeff") ? text.substring(1) : text);
        } catch (JsonParseException error) {
            throw new GigstackException(unreadable(call), !call.read, error);
        }
        // Some failures arrive with status 200.
        if (answer.isJsonObject() && new JsonPrimitive(false).equals(answer.getAsJsonObject().get("success"))) {
            throw ApiErrorInfo.exception(200, text, null, null, !call.read);
        }
        return answer;
    }

    private static String unreadable(Call call) {
        return "The API accepted the call but did not answer with a valid JSON object." + (call.read ? "" : " The operation did complete: do not repeat it.");
    }

    BinaryFile download(Call call, RequestOptions given) {
        RequestOptions options = given == null ? new RequestOptions() : given;
        if (apiKey == null && !call.open) {
            throw new GigstackException("The API key is missing: pass `apiKey` or set GIGSTACK_API_KEY.");
        }
        if (call.read && call.body != null) {
            throw new GigstackException("A GET call has no body; send the values as filters.");
        }
        URI url = url(call, options);
        checkIdempotency(call, options);
        // A little longer than the API itself, so that a slow stamp ends with its answer and not with a doubt.
        long limit = millis(options.timeout != null ? options.timeout : timeout != null ? timeout : Duration.ofSeconds(call.seconds + 5L));
        int retries = !call.read && !options.retryWrites ? 0 : options.maxRetries != null ? options.maxRetries : maxRetries;
        HttpRequest request = build(call, url, options);

        for (int attempt = 0; ; attempt++) {
            if (Thread.currentThread().isInterrupted()) {
                throw new GigstackConnectionException("The call was not sent: the thread was already interrupted.", false, null);
            }
            HttpResponse<byte[]> response;
            CompletableFuture<HttpResponse<byte[]>> pending = http.sendAsync(request, HttpResponse.BodyHandlers.ofByteArray());
            String hint = call.read ? "" : " The operation may have completed: check before you repeat it.";
            try {
                response = pending.get(limit, TimeUnit.MILLISECONDS);
            } catch (InterruptedException error) {
                pending.cancel(true);
                Thread.currentThread().interrupt();
                throw new GigstackConnectionException("The call was interrupted." + hint, !call.read, error);
            } catch (TimeoutException error) {
                pending.cancel(true);
                if (attempt < retries && call.read) {
                    pause(backoff(attempt), call);
                    continue;
                }
                throw new GigstackTimeoutException("The API did not answer within " + limit / 1000.0 + " s." + hint, !call.read, error);
            } catch (ExecutionException error) {
                if (attempt < retries && call.read && error.getCause() instanceof IOException) {
                    pause(backoff(attempt), call);
                    continue;
                }
                throw new GigstackConnectionException("The connection with the API failed." + hint, !call.read, error.getCause());
            }
            int status = response.statusCode();
            if (status >= 200 && status < 300) {
                return new BinaryFile(response.headers().firstValue("Content-Type").orElse(""), response.body(), "");
            }
            String requestId = REQUEST_IDS.stream().flatMap(name -> response.headers().firstValue(name).stream()).filter(id -> !id.isEmpty()).findFirst().orElse(null);
            Duration retryAfter = retryAfter(response.headers().firstValue("Retry-After").orElse(null));
            GigstackApiException failure = ApiErrorInfo.exception(status, new String(response.body(), StandardCharsets.UTF_8), requestId, retryAfter, !call.read);
            boolean busy = status == 502 || status == 503 || status == 504 || (status == 500 && call.read)
                    || (failure instanceof RateLimitException && ((RateLimitException) failure).retryable());
            Duration wait = retryAfter != null ? retryAfter : backoff(attempt);
            if (attempt < retries && busy && wait.compareTo(MAX_WAIT) <= 0) {
                pause(wait, call);
                continue;
            }
            throw failure;
        }
    }

    /** A key on an operation that ignores it would give a false sense of safety, and repeating it could stamp or charge twice. */
    private static void checkIdempotency(Call call, RequestOptions options) {
        String key = options.idempotencyKey;
        for (Map.Entry<String, String> header : options.headers.entrySet()) {
            key = key == null && "Idempotency-Key".equalsIgnoreCase(header.getKey()) ? String.valueOf(header.getValue()) : key;
        }
        if (key != null && !call.keyHeader) {
            throw new GigstackException(call.method + " " + call.path
                    + " does not read `idempotencyKey`. If the operation supports it, send `idempotency_key` in the body.");
        }
        if (key != null && !IDEMPOTENCY_KEY.matcher(key).matches()) {
            throw new GigstackException("`idempotencyKey` must have 8 to 128 letters, numbers or the symbols . _ : -");
        }
        if (options.retryWrites && !call.read && key == null) {
            throw new GigstackException("`retryWrites` needs an `idempotencyKey`; without it, a retry could stamp or charge twice.");
        }
    }

    Iterable<JsonObject> paginate(Call call, String style, RequestOptions options) {
        return () -> new Pages(call, style, options);
    }

    /** Goes through a list page by page. If it cannot finish, it fails instead of silently cutting the list short. */
    private final class Pages implements Iterator<JsonObject> {
        private final Call call;
        private final String style;
        private final RequestOptions options;
        private final JsonObject query;
        private final Set<String> seen = new HashSet<>();
        private final Deque<JsonObject> items = new ArrayDeque<>();
        private boolean more = true;
        private long asked;
        private long lastPage;
        private GigstackException incomplete;

        Pages(Call call, String style, RequestOptions options) {
            this.style = style;
            this.options = options;
            this.query = call.query == null ? new JsonObject() : Json.tree(call.query, true).getAsJsonObject();
            this.call = new Call(call, query);
            JsonElement first = query.get("page");
            boolean chosen = first != null && first.isJsonPrimitive() && first.getAsString().matches("[0-9]{1,9}");
            this.asked = chosen ? first.getAsLong() : style.equals("page") ? 1 : 0;
        }

        @Override
        public boolean hasNext() {
            while (items.isEmpty() && more) {
                load();
            }
            if (items.isEmpty() && incomplete != null) {
                throw incomplete;
            }
            return !items.isEmpty();
        }

        @Override
        public JsonObject next() {
            if (!hasNext()) {
                throw new NoSuchElementException();
            }
            return items.remove();
        }

        /** Hands over what arrived in this page and then says that the rest is missing. */
        private void stop(String reason) {
            more = false;
            incomplete = new GigstackException(reason + "; the list is incomplete.");
        }

        private void load() {
            Page page = new Page(answer(call, options), style);
            long number = page.page() != null ? page.page() : asked;
            if (number > 0 && number <= lastPage) {
                stop("The API repeated the same page");
                return;
            }
            items.addAll(page.data());
            String cursor = page.cursor();
            more = page.hasMore();
            if (page.odd) {
                stop("The list has an item that is not an object");
            } else if (!more) {
                if (page.truncated()) {
                    stop("The API only checked some of the documents; use a narrower filter");
                }
            } else if (cursor != null) {
                if (!seen.add(cursor)) {
                    stop("The API repeated the same page");
                }
                query.addProperty(style, cursor);
            } else if (number > 0 && !page.data().isEmpty()) {
                lastPage = number;
                asked = number + 1;
                query.remove(style);
                query.addProperty("page", asked);
            } else {
                stop("The API says there are more results but not how to ask for them");
            }
        }
    }

    /** Checks an identifier and encodes it to use it inside a path. */
    static String segment(String value, String name) {
        if (value == null || value.isBlank() || value.equals(".") || value.equals("..") || BAD_SEGMENT.matcher(value).find()) {
            throw new GigstackException("`" + name + "` is not a valid identifier: it is empty or has characters that would change the path.");
        }
        return encode(value);
    }

    private static String encode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20").replace("*", "%2A").replace("%7E", "~");
    }

    private static String checkKey(String value) {
        String key = value == null ? "" : value.trim();
        if (key.chars().anyMatch(c -> c <= ' ' || c > '~')) {
            throw new GigstackException("The API key has spaces or characters that are not valid. Copy it again.");
        }
        return key.isEmpty() ? null : key;
    }

    private static String checkBaseUrl(String configured) {
        String value = configured == null || configured.isEmpty() ? DEFAULT_BASE_URL : configured.trim();
        URI url;
        try {
            url = URI.create(value);
        } catch (IllegalArgumentException error) {
            throw new GigstackException("The API address is not valid: " + value, error);
        }
        boolean local = "http".equalsIgnoreCase(url.getScheme()) && Set.of("localhost", "127.0.0.1", "[::1]").contains(String.valueOf(url.getHost()));
        if (url.getHost() == null || !("https".equalsIgnoreCase(url.getScheme()) || local)) {
            throw new GigstackException("The API address must use https.");
        }
        if (url.getRawQuery() != null || url.getRawFragment() != null || url.getRawUserInfo() != null) {
            throw new GigstackException("The API address must not have a user, parameters or a fragment.");
        }
        return value.replaceAll("/+$", "");
    }

    private HttpRequest build(Call call, URI url, RequestOptions options) {
        HttpRequest.Builder request = HttpRequest.newBuilder(url);
        request.setHeader("Accept", "application/json");
        try {
            options.headers.forEach((name, value) -> {
                checkHeader(name, value);
                if (!name.equalsIgnoreCase("Authorization")) {
                    request.setHeader(name, value);
                }
            });
        } catch (IllegalArgumentException | NullPointerException error) {
            throw new GigstackException("There is a header that cannot be sent: " + error.getMessage(), error);
        }
        request.setHeader("User-Agent", "gigstack-sdk-java/" + VERSION);
        if (options.idempotencyKey != null) {
            request.setHeader("Idempotency-Key", options.idempotencyKey);
        }
        if (!call.open) {
            request.setHeader("Authorization", "Bearer " + apiKey);
        }
        byte[] body = {};
        if (call.kind == Call.Kind.MULTIPART) {
            String boundary = "gigstack-" + UUID.randomUUID();
            request.setHeader("Content-Type", "multipart/form-data; boundary=" + boundary);
            body = multipart((Input<?>) call.body, boundary);
        } else if (call.body != null) {
            request.setHeader("Content-Type", call.kind == Call.Kind.FORM ? "application/x-www-form-urlencoded" : "application/json");
            JsonElement values = Json.tree(call.body, false);
            body = (call.kind == Call.Kind.FORM ? form(values.getAsJsonObject()) : Json.GSON.toJson(values)).getBytes(StandardCharsets.UTF_8);
        }
        return request.method(call.method, body.length == 0 && call.body == null ? HttpRequest.BodyPublishers.noBody() : HttpRequest.BodyPublishers.ofByteArray(body)).build();
    }

    private static String form(JsonObject values) {
        return values.entrySet().stream().filter(entry -> !entry.getValue().isJsonNull())
                .map(entry -> pair(entry.getKey(), scalar(entry.getValue()))).collect(Collectors.joining("&"));
    }

    /** An empty one protects nothing, and Java would replace accented letters with question marks. */
    private static void checkHeader(String name, String value) {
        if (value == null || value.isBlank() || value.chars().anyMatch(c -> c < ' ' || c > '~')) {
            throw new GigstackException("The header " + name + " is empty or has characters that are not valid. Use plain letters, numbers and common symbols.");
        }
    }

    private static byte[] multipart(Input<?> body, String boundary) {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        Map<String, Object> fields = body == null ? Collections.emptyMap() : body.toMap();
        fields.forEach((name, value) -> {
            if (value == null) {
                return;
            }
            String head = "--" + boundary + "\r\nContent-Disposition: form-data; name=\"" + quote(name) + "\"";
            if (value instanceof FileUpload) {
                FileUpload file = (FileUpload) value;
                head += "; filename=\"" + quote(file.fileName) + "\"\r\nContent-Type: " + clean(file.contentType);
                out.writeBytes((head + "\r\n\r\n").getBytes(StandardCharsets.UTF_8));
                out.writeBytes(file.data);
            } else {
                JsonElement json = Json.tree(value, false);
                String text = json.isJsonPrimitive() ? json.getAsString() : Json.GSON.toJson(json);
                out.writeBytes((head + "\r\n\r\n" + text).getBytes(StandardCharsets.UTF_8));
            }
            out.writeBytes("\r\n".getBytes(StandardCharsets.UTF_8));
        });
        out.writeBytes(("--" + boundary + "--\r\n").getBytes(StandardCharsets.UTF_8));
        return out.toByteArray();
    }

    private static String clean(String value) {
        return value.replaceAll("[\r\n]", " ");
    }

    private static String quote(String value) {
        return clean(value).replace("\"", "%22");
    }

    private URI url(Call call, RequestOptions options) {
        // Public operations have no account, so the team of the client does not apply to them.
        String actingTeam = options.team != null ? options.team : call.open ? null : team;
        if (actingTeam != null && !call.team) {
            // If it were ignored, the call would act on your own account.
            throw new GigstackException(call.method + " " + call.path + " cannot act on another team. Use a client without a team.");
        }
        List<String> pairs = new ArrayList<>();
        JsonElement tree = call.query == null ? new JsonObject() : Json.tree(call.query, true);
        if (!tree.isJsonObject()) {
            throw new GigstackException("The filters must be an object with names and values.");
        }
        JsonObject filters = tree.getAsJsonObject();
        for (Map.Entry<String, JsonElement> entry : filters.entrySet()) {
            String name = entry.getKey();
            JsonElement value = entry.getValue();
            if (value.isJsonNull()) {
                continue;
            }
            if (name.equals("team") && actingTeam != null) {
                if (!scalar(value).equals(actingTeam)) {
                    throw new GigstackException("The call has two different teams.");
                }
                continue;
            }
            if (value.isJsonArray()) {
                List<String> items = new ArrayList<>();
                value.getAsJsonArray().forEach(item -> items.add(scalar(item)));
                if (items.isEmpty()) {
                    // Without this error the whole list would come back, as if there were no filter.
                    throw new GigstackException("The filter `" + name + "` is empty.");
                }
                pairs.add(pair(name, String.join(",", items)));
            } else if (value.isJsonObject()) {
                value.getAsJsonObject().entrySet().stream()
                        .filter(item -> !item.getValue().isJsonNull())
                        .forEach(item -> pairs.add(pair(
                                name.equals("metadata") ? "metadata." + item.getKey() : name + "[" + item.getKey() + "]", scalar(item.getValue()))));
            } else {
                pairs.add(pair(name, scalar(value)));
            }
        }
        if (actingTeam != null) {
            pairs.add(pair("team", actingTeam));
        }
        return URI.create(baseUrl + call.path + (pairs.isEmpty() ? "" : "?" + String.join("&", pairs)));
    }

    private static String pair(String name, String value) {
        return encode(name) + "=" + encode(value);
    }

    private static String scalar(JsonElement value) {
        return value.isJsonPrimitive() ? value.getAsString() : Json.GSON.toJson(value);
    }

    private static Duration retryAfter(String value) {
        if (value == null) {
            return null;
        }
        try {
            return Duration.ofSeconds(Math.max(0, Long.parseLong(value.trim())));
        } catch (NumberFormatException notSeconds) {
            try {
                Duration wait = Duration.between(Instant.now(), ZonedDateTime.parse(value.trim(), DateTimeFormatter.RFC_1123_DATE_TIME));
                return wait.isNegative() ? Duration.ZERO : wait;
            } catch (DateTimeException notDate) {
                return null;
            }
        }
    }

    private static Duration backoff(int attempt) {
        double seconds = Math.min(8, 0.5 * Math.pow(2, attempt)) * (0.5 + ThreadLocalRandom.current().nextDouble() / 2);
        return Duration.ofMillis((long) (seconds * 1000));
    }

    private static void pause(Duration wait, Call call) {
        try {
            Thread.sleep(wait.toMillis());
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new GigstackConnectionException("The wait between attempts was interrupted.", !call.read, error);
        }
    }
}
