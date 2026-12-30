import com.google.gson.JsonObject;
import pro.gigstack.GigstackClient;
import pro.gigstack.GigstackException;
import pro.gigstack.Page;
import pro.gigstack.model.ClientsListQuery;

/** Lists your clients. It does not change anything. */
final class Quickstart {
    public static void main(String[] args) {
        GigstackClient gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY
        System.out.println("API: " + gigstack.auth().health());
        try {
            Page page = gigstack.clients().list(new ClientsListQuery().limit(5));
            System.out.println("First page: " + page.data().size() + " clients. More: " + page.hasMore());
            int total = 0;
            for (JsonObject client : gigstack.clients().listAutoPaging()) {
                total += client.has("id") ? 1 : 0;
            }
            System.out.println("All the pages: " + total + " clients");
        } catch (GigstackException error) {
            System.out.println(error.getMessage());
        }
    }
}
