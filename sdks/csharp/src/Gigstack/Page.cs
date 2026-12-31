using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Text.Json.Nodes;

namespace Gigstack;

/// <summary>One page of a list.</summary>
public sealed class Page
{
    private Page(JsonNode raw, IReadOnlyList<JsonNode> data) => (Raw, Data) = (raw, data);

    /// <summary>Items of this page.</summary>
    public IReadOnlyList<JsonNode> Data { get; }

    /// <summary>Whether there are more pages. The <c>AutoPaging</c> methods ask for them on their own.</summary>
    public bool HasMore { get; private set; }

    /// <summary>Cursor of the next page, in the lists that use <c>next</c> or <c>starting_after</c>.</summary>
    public string? Next { get; private set; }

    /// <summary>Cursor of the next page, in the lists that use <c>cursor</c>.</summary>
    public string? NextCursor { get; private set; }

    /// <summary>How many items the whole list has, when the API says it.</summary>
    public long? TotalResults { get; private set; }

    /// <summary>How many items a search found, when the API says it.</summary>
    public long? Found { get; private set; }

    /// <summary>Number of this page, in the lists that use page numbers.</summary>
    public long? PageNumber { get; private set; }

    /// <summary>Items per page, in the lists that use page numbers.</summary>
    public long? PerPage { get; private set; }

    /// <summary><c>true</c> if the API stopped before it checked every document: the list may be missing some.</summary>
    public bool Truncated { get; private set; }

    /// <summary>The whole answer.</summary>
    public JsonNode Raw { get; }

    internal string? Cursor(string style) => style switch { "page" => null, "cursor" => NextCursor, _ => Next };

    internal static Page From(JsonNode answer, string style)
    {
        var root = answer as JsonObject;
        // Some lists come one level deeper, inside `data`.
        var nested = root?["data"] as JsonObject;
        var list = new[] { root?["data"], root?["items"], nested?["items"], nested?["data"], answer }.OfType<JsonArray>().FirstOrDefault()
            ?? throw new GigstackException("The API answered without the expected list; the list is incomplete.");
        var page = new Page(answer, list.OfType<JsonNode>().ToArray())
        {
            Next = Text("next"),
            NextCursor = Text("next_cursor") ?? (style == "cursor" ? Text("cursor") : null),
            TotalResults = Number("total_results"),
            Found = Number("found") ?? Number("total"),
            PageNumber = Number("page"),
            PerPage = Number("per_page") ?? Number("limit"),
            Truncated = Core.Flag(Get("truncated")) == true,
        };
        page.HasMore = Core.Flag(Get("has_more")) ?? (page.Data.Count > 0 && (style != "page"
            ? page.Cursor(style) is not null
            : page is not { Found: { } found, PageNumber: { } number, PerPage: { } size } || number * size < found));
        return page;

        JsonNode? Get(string name) => root?[name] ?? nested?[name];
        string? Text(string name) => Get(name) is JsonValue value && Core.Scalar(value) is { Length: > 0 } text ? text : null;
        long? Number(string name) => long.TryParse(Text(name), NumberStyles.Integer, CultureInfo.InvariantCulture, out var number) ? number : null;
    }
}
