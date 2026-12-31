package pro.gigstack;

/** The API did not answer within the time limit. */
public final class GigstackTimeoutException extends GigstackConnectionException {
    private static final long serialVersionUID = 1L;

    GigstackTimeoutException(String message, boolean mayHaveCompleted, Throwable cause) {
        super(message, mayHaveCompleted, cause);
    }
}
