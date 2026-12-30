using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Text.Json.Nodes;

namespace Gigstack;

/// <summary>A file to upload.</summary>
public sealed class FileUpload
{
    /// <summary>Creates a file to upload.</summary>
    public FileUpload(byte[] data, string fileName, string contentType = "application/octet-stream")
    {
        Data = data ?? throw new ArgumentNullException(nameof(data));
        FileName = fileName ?? throw new ArgumentNullException(nameof(fileName));
        ContentType = contentType ?? throw new ArgumentNullException(nameof(contentType));
    }

    /// <summary>Content.</summary>
    public byte[] Data { get; }

    /// <summary>File name.</summary>
    public string FileName { get; }

    /// <summary>Content type.</summary>
    public string ContentType { get; }
}

/// <summary>A file returned by the API.</summary>
public sealed class BinaryFile
{
    internal BinaryFile(string contentType, byte[] data, string fileName = "") => (ContentType, Data, FileName) = (contentType, data, fileName);

    /// <summary>Content type.</summary>
    public string ContentType { get; }

    /// <summary>Content.</summary>
    public byte[] Data { get; }

    /// <summary>Suggested file name.</summary>
    public string FileName { get; }

    /// <summary>The API sent the file as base64: in a list of files, in <c>content</c> or in a field with the name of its type.</summary>
    internal static BinaryFile Decode(JsonNode answer, string extension, string id)
    {
        var files = answer as JsonArray ?? (answer as JsonObject)?["files"] as JsonArray;
        var entry = files is null ? answer as JsonObject : files.OfType<JsonObject>().FirstOrDefault(IsWanted);
        var content = Text("content") ?? Text(extension);
        if (content is null) throw new GigstackException($"The API did not send the {extension.ToUpperInvariant()} file.");
        byte[] data;
        try
        {
            data = content.TrimStart().StartsWith("<", StringComparison.Ordinal) ? Encoding.UTF8.GetBytes(content) : Convert.FromBase64String(content);
        }
        catch (FormatException error)
        {
            throw new GigstackException($"The {extension.ToUpperInvariant()} file sent by the API cannot be read.", error);
        }
        var type = Text("content_type") ?? Text("mime_type") ?? Text("type");
        return new BinaryFile(type?.Contains("/") == true ? type : "application/" + extension, data, Text("filename") ?? $"{id}.{extension}");

        string? Text(string name) => entry?[name] is JsonValue value && Core.Scalar(value) is { Length: > 0 } text ? text : null;
        bool IsWanted(JsonObject file) => new[] { "content_type", "mime_type", "type", "filename" }
            .Any(name => file[name] is JsonValue value && Core.Scalar(value).EndsWith(extension, StringComparison.OrdinalIgnoreCase));
    }
}
