package pro.gigstack;

/** 400 or 422: the values are not valid, or the SAT rejected the document. Check {@link #details()}. */
public final class ValidationException extends GigstackApiException {
    private static final long serialVersionUID = 1L;

    ValidationException(ApiErrorInfo info) {
        super(info);
    }
}
