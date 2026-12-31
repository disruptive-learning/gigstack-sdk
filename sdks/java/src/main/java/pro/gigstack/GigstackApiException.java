package pro.gigstack;

import com.google.gson.JsonElement;

/** The API answered with an error. */
public class GigstackApiException extends GigstackException {
    private static final long serialVersionUID = 1L;

    private final transient ApiErrorInfo info;
    private final int status;

    GigstackApiException(ApiErrorInfo info) {
        super(info.message, info.mayHaveCompleted, null);
        this.info = info;
        this.status = info.status;
    }

    /** HTTP status. */
    public int status() {
        return status;
    }

    /** Stable error code, or {@code null} if the API does not send it. */
    public String code() {
        return info == null ? null : info.code;
    }

    /**
     * Detail of the error, or {@code null} if the API does not send it. When a stamp is rejected it is an object with
     * {@code code}, {@code retryable} and, if the invoice already existed, {@code duplicate} and {@code uuid}.
     */
    public JsonElement details() {
        return info == null ? null : info.details;
    }

    /** The whole answer, as text. */
    public String body() {
        return info == null ? null : info.body;
    }

    /** Identifier of the request, or {@code null} if the API does not send it. */
    public String requestId() {
        return info == null ? null : info.requestId;
    }
}
