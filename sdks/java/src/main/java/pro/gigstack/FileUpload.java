package pro.gigstack;

import java.util.Objects;

/** A file to upload. */
public final class FileUpload {
    final byte[] data;
    final String fileName;
    final String contentType;

    /** Creates a file to upload. */
    public FileUpload(byte[] data, String fileName) {
        this(data, fileName, "application/octet-stream");
    }

    /** Creates a file to upload with its content type. */
    public FileUpload(byte[] data, String fileName, String contentType) {
        this.data = Objects.requireNonNull(data, "data").clone();
        this.fileName = Objects.requireNonNull(fileName, "fileName");
        this.contentType = Objects.requireNonNull(contentType, "contentType");
    }
}
