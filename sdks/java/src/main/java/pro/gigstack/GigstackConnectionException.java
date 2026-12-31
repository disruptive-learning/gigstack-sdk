package pro.gigstack;

/** There was no answer from the API. Check {@link #mayHaveCompleted()} before you repeat the call. */
public class GigstackConnectionException extends GigstackException {
    private static final long serialVersionUID = 1L;

    GigstackConnectionException(String message, boolean mayHaveCompleted, Throwable cause) {
        super(message, mayHaveCompleted, cause);
    }
}
