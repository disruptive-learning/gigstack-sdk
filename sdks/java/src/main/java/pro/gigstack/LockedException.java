package pro.gigstack;

/** 423: the team is frozen and does not accept writes. */
public final class LockedException extends GigstackApiException {
    private static final long serialVersionUID = 1L;

    LockedException(ApiErrorInfo info) {
        super(info);
    }
}
