package pro.gigstack;

/** 409: the operation conflicts with the current state. */
public final class ConflictException extends GigstackApiException {
    private static final long serialVersionUID = 1L;

    ConflictException(ApiErrorInfo info) {
        super(info);
    }
}
