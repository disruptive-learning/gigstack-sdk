package pro.gigstack;

import java.io.BufferedInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.Socket;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.function.BiFunction;

/** Mock server: keeps every request and answers what the test says. */
final class MockServer implements AutoCloseable {
    static final class Seen {
        String method;
        String path;
        String query = "";
        final Map<String, String> headers = new TreeMap<>(String.CASE_INSENSITIVE_ORDER);
        byte[] body = {};

        String text() {
            return new String(body, StandardCharsets.UTF_8);
        }
    }

    static final class Reply {
        int status = 200;
        byte[] body = "{\"data\":[]}".getBytes(StandardCharsets.UTF_8);
        final Map<String, String> headers = new TreeMap<>(Map.of("Content-Type", "application/json"));
        long hang;
        boolean drop;

        Reply status(int value) {
            status = value;
            return this;
        }

        Reply body(String value) {
            body = value.getBytes(StandardCharsets.UTF_8);
            return this;
        }

        Reply header(String name, String value) {
            headers.put(name, value);
            return this;
        }

        Reply drop() {
            drop = true;
            return this;
        }

        Reply hang(long millis) {
            hang = millis;
            return drop();
        }
    }

    final List<Seen> calls = new CopyOnWriteArrayList<>();
    volatile BiFunction<Seen, Integer, Reply> reply = (call, n) -> new Reply();
    private final ServerSocket socket;

    MockServer() throws IOException {
        socket = new ServerSocket(0, 50, InetAddress.getByName("127.0.0.1"));
        start(() -> {
            while (true) {
                Socket client = socket.accept();
                start(() -> serve(client));
            }
        });
    }

    String url() {
        return "http://127.0.0.1:" + socket.getLocalPort() + "/v2";
    }

    @Override
    public void close() throws IOException {
        socket.close();
    }

    private interface Task {
        void run() throws Exception;
    }

    private static void start(Task task) {
        Thread thread = new Thread(() -> {
            try {
                task.run();
            } catch (Exception closed) {
                // The test ended or the client closed the connection.
            }
        });
        thread.setDaemon(true);
        thread.start();
    }

    private void serve(Socket client) throws Exception {
        try (client) {
            InputStream in = new BufferedInputStream(client.getInputStream());
            for (String first = line(in); first != null; first = line(in)) {
                Seen call = new Seen();
                String[] parts = first.split(" ");
                call.method = parts[0];
                String[] target = parts[1].split("\\?", 2);
                call.path = target[0];
                call.query = target.length > 1 ? target[1] : "";
                for (String header = line(in); header != null && !header.isEmpty(); header = line(in)) {
                    String[] pair = header.split(":", 2);
                    call.headers.merge(pair[0], pair[1].trim(), (a, b) -> a + " + " + b);
                }
                call.body = in.readNBytes(Integer.parseInt(call.headers.getOrDefault("Content-Length", "0")));
                calls.add(call);
                Reply answer = reply.apply(call, calls.size());
                Thread.sleep(answer.hang);
                if (answer.drop) {
                    return;
                }
                StringBuilder head = new StringBuilder("HTTP/1.1 " + answer.status + " X\r\nContent-Length: " + answer.body.length + "\r\n");
                answer.headers.forEach((name, value) -> head.append(name).append(": ").append(value).append("\r\n"));
                ByteArrayOutputStream out = new ByteArrayOutputStream();
                out.writeBytes(head.append("\r\n").toString().getBytes(StandardCharsets.UTF_8));
                out.writeBytes(answer.body);
                client.getOutputStream().write(out.toByteArray());
                client.getOutputStream().flush();
            }
        }
    }

    private static String line(InputStream in) throws IOException {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        for (int c = in.read(); c != '\n'; c = in.read()) {
            if (c < 0) {
                return null;
            }
            if (c != '\r') {
                out.write(c);
            }
        }
        return out.toString(StandardCharsets.UTF_8);
    }
}
