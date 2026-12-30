package pro.gigstack;

import java.util.Collections;

/** What the generated methods say about an operation. */
final class Call {
    enum Kind { JSON, MULTIPART, FORM }

    final String method;
    final String path;
    final boolean read;
    Object query;
    Object body;
    Kind kind = Kind.JSON;
    boolean open;
    boolean team = true;
    boolean keyHeader;
    int seconds = 60;

    Call(String method, String path) {
        this.method = method;
        this.path = path;
        this.read = method.equals("GET") || method.equals("HEAD");
    }

    /** Another call to the same operation, with other filters. */
    Call(Call other, Object query) {
        this(other.method, other.path);
        this.query = query;
        this.body = other.body;
        this.kind = other.kind;
        this.open = other.open;
        this.team = other.team;
        this.keyHeader = other.keyHeader;
        this.seconds = other.seconds;
    }

    Call query(Object value) {
        query = value;
        return this;
    }

    Call body(Object value) {
        body = value;
        return this;
    }

    Call emptyBody() {
        return body(Collections.emptyMap());
    }

    Call multipart() {
        kind = Kind.MULTIPART;
        return this;
    }

    Call form() {
        kind = Kind.FORM;
        return this;
    }

    /** The operation does not use the API key. */
    Call open() {
        open = true;
        return this;
    }

    /** The operation cannot act on another team. */
    Call noTeam() {
        team = false;
        return this;
    }

    /** The operation reads the {@code Idempotency-Key} header. */
    Call keyHeader() {
        keyHeader = true;
        return this;
    }

    /** How long the API may take to answer. */
    Call seconds(int value) {
        seconds = value;
        return this;
    }
}
