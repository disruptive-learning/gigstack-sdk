using System;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;

namespace Gigstack;

/// <summary>
/// Client of the gigstack API v2. Create only one and use it in your whole application.
/// <code>
/// var gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY
/// var page = await gigstack.Clients.ListAsync(new() { Limit = 10 });
/// </code>
/// </summary>
public sealed partial class GigstackClient
{
    private readonly Core _core;

    /// <summary>Creates the client with the key in <c>GIGSTACK_API_KEY</c>.</summary>
    public GigstackClient() : this(new GigstackOptions()) { }

    /// <summary>Creates the client with your key.</summary>
    public GigstackClient(string apiKey) : this(new GigstackOptions { ApiKey = apiKey }) { }

    /// <summary>Creates the client with another configuration.</summary>
    public GigstackClient(GigstackOptions options) : this(new Core(options)) { }

    /// <summary>gigstack Connect: a client that acts on another team.</summary>
    public GigstackClient WithTeam(string team) => new(_core.WithTeam(team));

    /// <summary>Calls any operation of the API and returns the whole answer, not only its <c>data</c>.</summary>
    /// <param name="method">HTTP method.</param>
    /// <param name="path">Path, for example <c>/pricing</c>.</param>
    /// <param name="query">Filters, as an anonymous object or a dictionary.</param>
    /// <param name="body">Values, as an anonymous object or a dictionary.</param>
    /// <param name="options">Options of this call.</param>
    /// <param name="cancellationToken">Lets you cancel the call.</param>
    public Task<JsonNode> RequestAsync(string method, string path, object? query = null, object? body = null, RequestOptions? options = null,
        CancellationToken cancellationToken = default)
    {
        if (!path.StartsWith("/", StringComparison.Ordinal) || path.StartsWith("//", StringComparison.Ordinal)
            || Regex.IsMatch(path, @"[\s?#\\]|%(2e|2f|5c)|(^|/)\.\.?(/|$)", RegexOptions.IgnoreCase))
        {
            throw new GigstackException("The path must start with `/` and have no parameters; pass them in `query`.");
        }
        return _core.RequestAsync(new(method.ToUpperInvariant(), path) { Query = query, Body = body, KeyHeader = true, Seconds = 120 }, options, cancellationToken);
    }
}
