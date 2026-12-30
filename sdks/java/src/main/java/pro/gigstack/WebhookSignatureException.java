package pro.gigstack;

/** The signature of a webhook is not valid. */
public final class WebhookSignatureException extends GigstackException {
    private static final long serialVersionUID = 1L;

    WebhookSignatureException(String message) {
        super(message);
    }

    WebhookSignatureException(String message, Throwable cause) {
        super(message, cause);
    }
}
