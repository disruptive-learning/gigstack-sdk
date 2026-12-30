import com.google.gson.JsonObject;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import pro.gigstack.WebhookSignature;
import pro.gigstack.WebhookSignatureException;

/** Receives webhooks at http://localhost:8080/ and verifies their signature. */
final class Webhooks {
    public static void main(String[] args) throws IOException {
        String secret = System.getenv("GIGSTACK_WEBHOOK_SECRET");
        HttpServer server = HttpServer.create(new InetSocketAddress("localhost", 8080), 0);
        server.createContext("/", call -> {
            int status = 200;
            try {
                JsonObject event = WebhookSignature.verify(call.getRequestBody().readAllBytes(), call.getRequestHeaders()::getFirst, secret);
                System.out.println("Event: " + event.get("type"));
            } catch (WebhookSignatureException error) {
                System.out.println(error.getMessage());
                status = 400;
            }
            call.sendResponseHeaders(status, -1);
            call.close();
        });
        server.start();
        System.out.println("Waiting for webhooks at http://localhost:8080/");
    }
}
