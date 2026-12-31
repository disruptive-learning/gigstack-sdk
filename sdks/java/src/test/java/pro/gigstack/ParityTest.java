package pro.gigstack;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertInstanceOf;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;
import pro.gigstack.MockServer.Reply;
import pro.gigstack.MockServer.Seen;
import pro.gigstack.model.Input;

/** Calls every operation of {@code spec/sdk-operations.json} against a mock server. */
class ParityTest {
    private static final String KEY = "test_bearer_token_123";

    static JsonObject spec(String name) throws Exception {
        return JsonParser.parseString(Files.readString(Path.of("..", "..", "spec", name))).getAsJsonObject();
    }

    @Test
    void everyOperation() throws Exception {
        JsonObject spec = spec("sdk-operations.json");
        int total = 0;
        try (MockServer server = new MockServer()) {
            // Public operations must work without a key.
            GigstackClient withKey = new GigstackClient(new GigstackOptions().apiKey(KEY).baseUrl(server.url()).maxRetries(0));
            GigstackClient withoutKey = new GigstackClient(new GigstackOptions().apiKey("").baseUrl(server.url()).maxRetries(0));
            for (JsonElement item : spec.getAsJsonArray("operations")) {
                JsonObject operation = item.getAsJsonObject();
                try {
                    check(server, operation, text(operation, "auth").equals("bearer") ? withKey : withoutKey);
                } catch (Exception | AssertionError error) {
                    throw new AssertionError(text(operation, "operationId") + ": " + error, error);
                }
                total++;
            }
        }
        assertEquals(378, total);
        long resources = Arrays.stream(GigstackClient.class.getMethods()).filter(m -> m.getReturnType().getSimpleName().endsWith("Resource")).count();
        assertEquals(30, resources);
        assertEquals(spec.getAsJsonObject("counts").get("resources").getAsInt(), resources);
    }

    private static void check(MockServer server, JsonObject operation, GigstackClient client) throws Exception {
        String name = text(operation, "resource_camel");
        Object resource = find(client, name.equalsIgnoreCase("oauth2") ? "oauth2" : name.equalsIgnoreCase("apiKeys") ? "apiKeys" : name).get(0).invoke(client);
        String method = text(operation, "method_camel");
        // The manifest lists `getAirtableOperation` as paginated, but it returns the status of an operation.
        boolean list = operation.get("pagination").isJsonObject() && !text(operation, "operationId").equals("getAirtableOperation");
        JsonObject pagination = list ? operation.getAsJsonObject("pagination") : new JsonObject();
        String style = list ? text(pagination, "style") : "";
        server.reply = (call, n) -> new Reply().body(answer(style, call.query.contains("tok_2") || call.query.contains("page=2")));

        List<Method> versions = find(resource, method);
        for (Method version : versions) {
            boolean full = version == versions.get(versions.size() - 1);
            assertEquals(operation.get("deprecated").getAsBoolean(), version.isAnnotationPresent(Deprecated.class));
            // The short versions leave out the filters, the values or the options; some operations need them.
            Object result;
            try {
                result = invoke(version, resource, operation);
            } catch (GigstackException missing) {
                assertTrue(!full && names(operation, "required_header_params").size() > 0, missing.toString());
                continue;
            }
            Seen seen = server.calls.get(server.calls.size() - 1);
            assertEquals(text(operation, "http_method"), seen.method);
            assertEquals("/v2" + text(operation, "relative_path").replaceAll("\\{(\\w+)}", "test_$1"), seen.path);
            assertEquals(text(operation, "auth").equals("bearer") ? "Bearer " + KEY : null, seen.headers.get("Authorization"));
            assertEquals("gigstack-sdk-java/0.1.0", seen.headers.get("User-Agent"));
            if (names(operation, "response_content_types").equals(List.of("text/html"))) {
                assertInstanceOf(BinaryFile.class, result);
            } else if (list) {
                assertEquals("1", ((Page) result).data().get(0).get("id").getAsString());
                assertTrue(((Page) result).hasMore());
            } else if (text(operation, "unwrap_mode").equals("raw")) {
                assertTrue(((JsonObject) result).getAsJsonObject("data").has("id"));
            } else {
                assertEquals("res", ((JsonObject) result).get("id").getAsString());
            }
            if (!full) {
                continue;
            }
            for (String filter : names(operation, "required_query_params")) {
                assertTrue(seen.query.contains(filter + "="), filter);
            }
            assertEquals(names(operation, "required_header_params").size() > 0, seen.headers.containsKey("Idempotency-Key"));
            String type = seen.headers.get("Content-Type");
            assertEquals(operation.get("content_type").isJsonNull() ? null : text(operation, "content_type"), type == null ? null : type.split(";")[0]);
            for (String field : names(operation, "required_body_fields")) {
                assertTrue(seen.text().contains(field), field);
            }
        }
        if (list) {
            for (Method version : find(resource, method + "AutoPaging")) {
                List<String> ids = new ArrayList<>();
                for (Object item : (Iterable<?>) invoke(version, resource, operation)) {
                    ids.add(((JsonObject) item).get("id").getAsString());
                }
                assertEquals(List.of("1", "2"), ids);
                String[] query = server.calls.get(server.calls.size() - 1).query.split("&");
                assertTrue(Arrays.stream(query).anyMatch(pair -> pair.startsWith(text(pagination, "request_param") + "=")), String.join("&", query));
            }
        }
    }

    /** Every version of a method, from the shortest to the longest. */
    private static List<Method> find(Object target, String name) {
        List<Method> found = Arrays.stream(target.getClass().getMethods()).filter(m -> m.getName().equals(name))
                .sorted(Comparator.comparing(Method::getParameterCount)).collect(Collectors.toList());
        assertTrue(!found.isEmpty(), "missing method: " + name);
        return found;
    }

    private static Object invoke(Method method, Object resource, JsonObject operation) throws Exception {
        List<Object> arguments = new ArrayList<>();
        for (Class<?> type : method.getParameterTypes()) {
            if (type == String.class) {
                arguments.add("test_" + names(operation, "path_params").get(arguments.size()));
            } else if (type == RequestOptions.class) {
                RequestOptions options = new RequestOptions();
                if (names(operation, "required_header_params").size() > 0) {
                    options.idempotencyKey("idem_parity_0123456789");
                }
                if (names(operation, "required_query_params").contains("team")) {
                    options.team("team_parity");
                }
                arguments.add(options);
            } else {
                Input<?> input = (Input<?>) type.getConstructor().newInstance();
                boolean query = type.getSimpleName().endsWith("Query");
                for (String field : names(operation, query ? "required_query_params" : "required_body_fields")) {
                    boolean file = Arrays.stream(type.getMethods()).anyMatch(m -> m.getName().equals(camel(field)) && Arrays.equals(m.getParameterTypes(), new Class<?>[] {FileUpload.class}));
                    if (!query || !field.equals("team")) {
                        input.set(field, file ? new FileUpload(new byte[] {1, 2}, "sample.bin") : "val_" + field);
                    }
                }
                arguments.add(input);
            }
        }
        try {
            return method.invoke(resource, arguments.toArray());
        } catch (InvocationTargetException error) {
            throw (RuntimeException) error.getCause();
        }
    }

    private static String camel(String name) {
        StringBuilder out = new StringBuilder();
        for (String part : name.split("_")) {
            out.append(out.length() == 0 ? part : Character.toUpperCase(part.charAt(0)) + part.substring(1));
        }
        return out.toString();
    }

    private static String text(JsonObject from, String name) {
        return from.get(name).getAsString();
    }

    private static List<String> names(JsonObject operation, String key) {
        List<String> out = new ArrayList<>();
        operation.getAsJsonArray(key).forEach(item -> out.add(item.getAsString()));
        return out;
    }

    private static String answer(String style, boolean second) {
        String data = "{\"data\":[{\"id\":\"" + (second ? 2 : 1) + "\"}]";
        switch (style) {
            case "":
                return "{\"success\":true,\"data\":{\"id\":\"res\"}}";
            case "page":
                return data + ",\"found\":2,\"per_page\":1,\"page\":" + (second ? 2 : 1) + "}";
            default:
                return data + ",\"has_more\":" + !second + ",\"" + (style.equals("cursor") ? "next_cursor" : "next") + "\":" + (second ? "null" : "\"tok_2\"") + "}";
        }
    }
}
