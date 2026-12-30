package pro.gigstack;

/** 401: the key is missing, not valid or expired. */
public final class AuthenticationException extends GigstackApiException {
    private static final long serialVersionUID = 1L;

    AuthenticationException(ApiErrorInfo info) {
        super(info);
    }
}
