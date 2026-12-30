package pro.gigstack;

/** Base error of the SDK. */
public class GigstackException extends RuntimeException {
    private static final long serialVersionUID = 1L;

    private final boolean mayHaveCompleted;

    /** Creates the error. */
    public GigstackException(String message) {
        this(message, false, null);
    }

    /** Creates the error with its cause. */
    public GigstackException(String message, Throwable cause) {
        this(message, false, cause);
    }

    GigstackException(String message, boolean mayHaveCompleted, Throwable cause) {
        super(message, cause);
        this.mayHaveCompleted = mayHaveCompleted;
    }

    /**
     * {@code true} if the operation may have completed in spite of the error. Look for the document before you
     * repeat it: repeating blindly may stamp or charge twice.
     */
    public boolean mayHaveCompleted() {
        return mayHaveCompleted;
    }
}
