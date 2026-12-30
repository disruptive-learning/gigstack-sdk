package pro.gigstack;

/** 404: the resource does not exist for this key. */
public final class NotFoundException extends GigstackApiException {
    private static final long serialVersionUID = 1L;

    NotFoundException(ApiErrorInfo info) {
        super(info);
    }
}
