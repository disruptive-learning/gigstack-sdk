package pro.gigstack;

/** 403: check the plan, the mode and the team of the key. */
public final class PermissionException extends GigstackApiException {
    private static final long serialVersionUID = 1L;

    PermissionException(ApiErrorInfo info) {
        super(info);
    }
}
