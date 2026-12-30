package pro.gigstack;

/** 5xx: error of the server. */
public final class ServerException extends GigstackApiException {
    private static final long serialVersionUID = 1L;

    ServerException(ApiErrorInfo info) {
        super(info);
    }
}
