package pro.gigstack;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
import java.util.Locale;

/** A file returned by the API. */
public final class BinaryFile {
    private final String contentType;
    private final byte[] data;
    private final String fileName;

    BinaryFile(String contentType, byte[] data, String fileName) {
        this.contentType = contentType;
        this.data = data;
        this.fileName = fileName;
    }

    /** Content type. */
    public String contentType() {
        return contentType;
    }

    /** Content. */
    public byte[] data() {
        return data.clone();
    }

    /** Suggested file name. */
    public String fileName() {
        return fileName;
    }

    /** The API sent the file as base64: in a list of files, in {@code content} or in a field with the name of its type. */
    static BinaryFile decode(JsonElement answer, String extension, String id) {
        JsonElement files = answer.isJsonObject() ? answer.getAsJsonObject().get("files") : answer;
        JsonObject entry = answer.isJsonObject() ? answer.getAsJsonObject() : new JsonObject();
        if (files instanceof JsonArray) {
            entry = new JsonObject();
            for (JsonElement file : (JsonArray) files) {
                if (entry.size() == 0 && file.isJsonObject() && isWanted(file.getAsJsonObject(), extension)) {
                    entry = file.getAsJsonObject();
                }
            }
        }
        String name = extension.toUpperCase(Locale.ROOT);
        String content = text(entry, "content") != null ? text(entry, "content") : text(entry, extension);
        if (content == null) {
            throw new GigstackException("The API did not send the " + name + " file.");
        }
        byte[] data;
        try {
            data = content.stripLeading().startsWith("<") ? content.getBytes(StandardCharsets.UTF_8) : Base64.getMimeDecoder().decode(strict(content));
        } catch (IllegalArgumentException error) {
            throw new GigstackException("The " + name + " file sent by the API cannot be read.", error);
        }
        String type = null;
        for (String field : new String[] {"type", "mime_type", "content_type"}) {
            String value = text(entry, field);
            type = value != null && value.contains("/") ? value : type;
        }
        String fileName = text(entry, "filename");
        return new BinaryFile(type != null ? type : "application/" + extension, data, fileName != null ? fileName : id + "." + extension);
    }

    /** The tolerant decoder skips the characters it does not know; here only line breaks are fine. */
    private static String strict(String content) {
        if (!content.matches("[A-Za-z0-9+/=\\s]*")) {
            throw new IllegalArgumentException("It is not base64.");
        }
        return content;
    }

    private static boolean isWanted(JsonObject file, String extension) {
        for (String field : new String[] {"content_type", "mime_type", "type", "filename"}) {
            String value = text(file, field);
            if (value != null && value.toLowerCase(Locale.ROOT).endsWith(extension)) {
                return true;
            }
        }
        return false;
    }

    private static String text(JsonObject entry, String name) {
        JsonElement value = entry.get(name);
        return value != null && value.isJsonPrimitive() && !value.getAsString().isEmpty() ? value.getAsString() : null;
    }
}
