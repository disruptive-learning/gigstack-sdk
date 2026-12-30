import com.google.gson.JsonObject;
import java.math.BigDecimal;
import java.util.List;
import java.util.UUID;
import pro.gigstack.BinaryFile;
import pro.gigstack.GigstackApiException;
import pro.gigstack.GigstackClient;
import pro.gigstack.GigstackException;
import pro.gigstack.model.ClientInput;
import pro.gigstack.model.ClientInputAddress;
import pro.gigstack.model.EmbeddedClientInput;
import pro.gigstack.model.InvoiceIncomeInput;
import pro.gigstack.model.InvoiceIncomeItemInput;
import pro.gigstack.model.InvoiceIncomeItemInputTaxes;
import pro.gigstack.model.InvoicesCancelBody;

/** Stamps an invoice, downloads its files and cancels it. Use a test key. */
final class Invoicing {
    public static void main(String[] args) {
        GigstackClient gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY
        JsonObject client = gigstack.clients().create(new ClientInput()
                .name("Escuela Kemper Urgate").legalName("ESCUELA KEMPER URGATE").taxId("EKU9003173C9").taxSystem("601").use("G03")
                .address(new ClientInputAddress().country("MEX").zip("42501")));
        try {
            JsonObject invoice = gigstack.invoices().createIncome(new InvoiceIncomeInput()
                    .client(new EmbeddedClientInput().id(client.get("id").getAsString()))
                    .currency("MXN").use("G03").paymentForm("03").paymentMethod("PUE")
                    .items(new InvoiceIncomeItemInput()
                            .description("One hour of consulting").productKey("80101500").unitKey("E48").quantity(1).unitPrice(1000)
                            .taxes(new InvoiceIncomeItemInputTaxes()
                                    .type("IVA").rate(new BigDecimal("0.16")).factor("Tasa").withholding(false).inclusive(false)))
                    // In your application, use your order number.
                    .idempotencyKey("example-" + UUID.randomUUID()));
            if (invoice.has("livemode") && invoice.get("livemode").getAsBoolean()) {
                throw new IllegalStateException("This example stamped a real invoice: use a test key.");
            }
            String uuid = invoice.get("uuid").getAsString();
            for (BinaryFile file : List.of(gigstack.invoices().downloadPdf(uuid), gigstack.invoices().downloadXml(uuid))) {
                System.out.println(file.fileName() + ": " + file.data().length + " bytes");
            }
            JsonObject cancelled = gigstack.invoices().cancel(uuid, new InvoicesCancelBody().motive("02"));
            System.out.println(uuid + ": " + cancelled.get("cancellation_status"));
        } catch (GigstackException error) {
            if (error.mayHaveCompleted()) {
                System.out.println(error.getMessage() + " Look for the invoice before you repeat the call.");
            } else if (error instanceof GigstackApiException) {
                GigstackApiException answer = (GigstackApiException) error;
                System.out.println(answer.getMessage() + " " + answer.code() + " " + answer.details());
            } else {
                throw error;
            }
        } finally {
            gigstack.clients().delete(client.get("id").getAsString());
        }
    }
}
