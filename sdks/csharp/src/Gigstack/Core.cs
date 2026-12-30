using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using System.Net.Http;
using System.Net.Http.Headers;
using System.Runtime.CompilerServices;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Text.Json.Serialization;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;

namespace Gigstack;

internal enum BodyKind { Json, Multipart, Form }

/// <summary>What the generated methods say about an operation.</summary>
internal sealed class Call
{
    internal Call(string method, string path) => (Method, Path) = (method, path);

    internal string Method { get; }
    internal string Path { get; }
    internal object? Query { get; set; }
    internal object? Body { get; set; }
    internal BodyKind Kind { get; set; }

    /// <summary>The operation does not use the API key.</summary>
    internal bool Public { get; set; }

    /// <summary>The operation can act on another team.</summary>
    internal bool Team { get; set; } = true;

    /// <summary>The operation reads the <c>Idempotency-Key</c> header.</summary>
    internal bool KeyHeader { get; set; }

    /// <summary>How long the API may take to answer.</summary>
    internal int Seconds { get; set; } = 60;

    internal Call WithQuery(object query)
    {
        var copy = (Call)MemberwiseClone();
        copy.Query = query;
        return copy;
    }

    internal bool IsRead => Method is "GET" or "HEAD";
}

/// <summary>Connection with the API: authentication, retries, errors and pagination.</summary>
internal sealed class Core
{
    internal const string DefaultBaseUrl = "https://api.gigstack.io/v2";
    internal static readonly string Version = typeof(Core).Assembly.GetName().Version!.ToString(3);
    internal static readonly string UserAgent = $"gigstack-sdk-csharp/{Version}";
    internal static readonly object EmptyBody = new Dictionary<string, object?>();
    private static readonly TimeSpan MaxWait = TimeSpan.FromSeconds(30);
    private static readonly HttpClient SharedClient = CreateClient();
    private static readonly JsonSerializerOptions Json = new();
    private static readonly JsonSerializerOptions QueryJson = new() { Converters = { new EpochConverter(), new EpochOffsetConverter() } };
    private static readonly Random Jitter = new();

    private readonly string? _apiKey;
    private readonly string _baseUrl;
    private readonly string? _team;
    private readonly TimeSpan? _timeout;
    private readonly int _maxRetries;
    private readonly HttpClient _http;

    internal Core(GigstackOptions options)
    {
        var key = (options.ApiKey ?? Environment.GetEnvironmentVariable("GIGSTACK_API_KEY") ?? "").Trim();
        if (key.Any(c => c is <= ' ' or > '~')) throw new GigstackException("The API key has spaces or characters that are not valid. Copy it again.");
        _apiKey = key.Length > 0 ? key : null;
        _baseUrl = CheckBaseUrl(options.BaseUrl ?? Setting("GIGSTACK_BASE_URL") ?? DefaultBaseUrl);
        _team = options.Team ?? Setting("GIGSTACK_TEAM");
        _timeout = options.Timeout;
        _maxRetries = options.MaxRetries;
        _http = options.HttpClient ?? SharedClient;
    }

    private Core(Core other, string team)
    {
        (_apiKey, _baseUrl, _timeout, _maxRetries, _http) = (other._apiKey, other._baseUrl, other._timeout, other._maxRetries, other._http);
        _team = team;
    }

    internal Core WithTeam(string team) => new(this, CheckTeam(team));

    /// <summary>An empty team would silently make the call act on your own account.</summary>
    internal static string CheckTeam(string? team) =>
        string.IsNullOrWhiteSpace(team) ? throw new GigstackException("The team is empty. To use your own account, leave it unset.") : team!;

    private static string? Setting(string name) => Environment.GetEnvironmentVariable(name) is { } value && value.Trim().Length > 0 ? value.Trim() : null;

    /// <summary>The <c>data</c> of the answer, or the whole answer when it has none.</summary>
    internal async Task<JsonNode> DataAsync(Call call, RequestOptions? options, CancellationToken cancellationToken)
    {
        var answer = await RequestAsync(call, options, cancellationToken).ConfigureAwait(false);
        return (answer as JsonObject)?["data"] ?? answer;
    }

    internal async Task<Page> PageAsync(Call call, string style, RequestOptions? options, CancellationToken cancellationToken) =>
        Page.From(await RequestAsync(call, options, cancellationToken).ConfigureAwait(false), style);

    /// <summary>The whole answer.</summary>
    internal async Task<JsonNode> RequestAsync(Call call, RequestOptions? options, CancellationToken cancellationToken)
    {
        var file = await DownloadAsync(call, options, cancellationToken).ConfigureAwait(false);
        if (file.Data.Length == 0) return new JsonObject();
        JsonNode answer;
        try
        {
            var mark = file.Data.Length > 2 && file.Data[0] == 0xEF && file.Data[1] == 0xBB && file.Data[2] == 0xBF ? 3 : 0;
            answer = JsonNode.Parse(file.Data.AsSpan(mark)) ?? new JsonObject();
        }
        catch (JsonException error)
        {
            throw new GigstackException("The API accepted the call but did not answer with valid JSON." + (call.IsRead ? "" : " The operation did complete: do not repeat it."), !call.IsRead, error);
        }
        // Some failures arrive with status 200.
        if (answer is JsonObject root && Flag(root["success"]) == false)
        {
            throw GigstackApiException.From(200, Encoding.UTF8.GetString(file.Data), null, null, !call.IsRead);
        }
        return answer;
    }

    internal async Task<BinaryFile> DownloadAsync(Call call, RequestOptions? options, CancellationToken cancellationToken)
    {
        options ??= new RequestOptions();
        if (_apiKey is null && !call.Public) throw new GigstackException("The API key is missing: pass `ApiKey` or set GIGSTACK_API_KEY.");
        if (call.IsRead && call.Body is not null) throw new GigstackException("A GET call has no body; send the values as filters.");
        var url = Url(call, options);
        CheckIdempotency(call, options);
        var json = call.Body is null || call.Kind != BodyKind.Json ? null : Convert(() => JsonSerializer.SerializeToUtf8Bytes(call.Body, call.Body.GetType(), Json));
        // A little longer than the API itself, so that a slow stamp ends with its answer and not with a doubt.
        var timeout = options.Timeout ?? _timeout ?? TimeSpan.FromSeconds(call.Seconds + 5);
        if (timeout <= TimeSpan.Zero || timeout.TotalMilliseconds > int.MaxValue) throw new GigstackException("`Timeout` must be greater than zero and shorter than 24 days.");
        var retries = call.IsRead || options.RetryWrites ? options.MaxRetries ?? _maxRetries : 0;

        for (var attempt = 0; ; attempt++)
        {
            using var request = new HttpRequestMessage(new HttpMethod(call.Method), url);
            AddHeaders(request, call, options);
            // Writes always carry content, even if empty: that way .NET does not repeat them on its own.
            if (!call.IsRead) request.Content = Content(call, json);

            using var limit = CancellationTokenSource.CreateLinkedTokenSource(cancellationToken);
            limit.CancelAfter(timeout);
            int status;
            byte[] data;
            string contentType;
            string? requestId;
            TimeSpan? retryAfter;
            try
            {
                using var response = await _http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead, limit.Token).ConfigureAwait(false);
                // On .NET Framework, only closing the response interrupts a read that stalled.
                using var abort = limit.Token.Register(response.Dispose);
                using var stream = await response.Content.ReadAsStreamAsync().ConfigureAwait(false);
                using var buffer = new MemoryStream();
                await stream.CopyToAsync(buffer, 81920, limit.Token).ConfigureAwait(false);
                data = buffer.ToArray();
                status = (int)response.StatusCode;
                contentType = response.Content.Headers.ContentType?.ToString() ?? "";
                requestId = new[] { "X-Request-Id", "X-Correlation-Id", "X-Cloud-Trace-Context" }
                    .Select(name => response.Headers.TryGetValues(name, out var ids) ? ids.FirstOrDefault() : null).FirstOrDefault(id => !string.IsNullOrEmpty(id));
                var after = response.Headers.RetryAfter;
                retryAfter = after?.Delta ?? (after?.Date is { } date ? date - DateTimeOffset.UtcNow : null);
                if (retryAfter < TimeSpan.Zero) retryAfter = TimeSpan.Zero;
            }
            catch (Exception error) when (limit.IsCancellationRequested || error is HttpRequestException or IOException or OperationCanceledException or ObjectDisposedException)
            {
                cancellationToken.ThrowIfCancellationRequested();
                if (attempt < retries && call.IsRead)
                {
                    await Task.Delay(Backoff(attempt), cancellationToken).ConfigureAwait(false);
                    continue;
                }
                var hint = call.IsRead ? "" : " The operation may have completed: check before you repeat it.";
                throw limit.IsCancellationRequested
                    ? new GigstackTimeoutException($"The API did not answer within {timeout.TotalSeconds.ToString(CultureInfo.InvariantCulture)} s.{hint}", !call.IsRead, error)
                    : new GigstackConnectionException($"The connection with the API failed.{hint}", !call.IsRead, error);
            }
            if (status is >= 200 and < 300) return new BinaryFile(contentType, data);
            var failure = GigstackApiException.From(status, Encoding.UTF8.GetString(data), requestId, retryAfter, !call.IsRead);
            if (attempt < retries && (status is 502 or 503 or 504 || (status == 500 && call.IsRead) || failure is RateLimitException { Retryable: true }))
            {
                var wait = retryAfter ?? Backoff(attempt);
                if (wait <= MaxWait)
                {
                    await Task.Delay(wait, cancellationToken).ConfigureAwait(false);
                    continue;
                }
            }
            throw failure;
        }
    }

    /// <summary>Goes through a list page by page. If it cannot finish, it fails instead of silently cutting the list short.</summary>
    internal async IAsyncEnumerable<JsonNode> PaginateAsync(Call call, string style, RequestOptions? options, [EnumeratorCancellation] CancellationToken cancellationToken)
    {
        var current = call.Query is IDictionary<string, object?> given ? new Dictionary<string, object?>(given) : new Dictionary<string, object?>();
        call = call.WithQuery(current);
        var seen = new HashSet<string>();
        var asked = style == "page" ? 1L : 0L;
        if (current.TryGetValue("page", out var first) && long.TryParse(System.Convert.ToString(first, CultureInfo.InvariantCulture), out var start)) asked = start;
        var lastPage = 0L;
        while (true)
        {
            var page = await PageAsync(call, style, options, cancellationToken).ConfigureAwait(false);
            var number = page.PageNumber ?? asked;
            if (number > 0 && number <= lastPage) throw new GigstackException("The API repeated the same page; the list is incomplete.");
            foreach (var item in page.Data) yield return item;
            if (!page.HasMore)
            {
                if (page.Truncated) throw new GigstackException("The API only checked some of the documents; the list is incomplete. Use a narrower filter.");
                yield break;
            }
            if (page.Cursor(style) is { } cursor)
            {
                if (!seen.Add(cursor)) throw new GigstackException("The API repeated the same page; the list is incomplete.");
                current[style] = cursor;
            }
            else if (number > 0 && page.Data.Count > 0)
            {
                lastPage = number;
                current.Remove(style);
                current["page"] = asked = number + 1;
            }
            else
            {
                throw new GigstackException("The API says there are more results but not how to ask for them; the list is incomplete.");
            }
        }
    }

    internal static bool? Flag(JsonNode? node) => node is JsonValue value && value.TryGetValue<bool>(out var flag) ? flag : null;

    /// <summary>Converts the values before sending anything; if it cannot, it says so with an SDK error.</summary>
    private static T Convert<T>(Func<T> action)
    {
        try
        {
            return action();
        }
        catch (Exception error) when (error is ArgumentException or FormatException or NotSupportedException or JsonException or InvalidOperationException)
        {
            throw new GigstackException("There is a value that cannot be sent: " + error.Message, error);
        }
    }

    /// <summary>Checks an identifier and encodes it to use it inside a path.</summary>
    internal static string Segment(string value, string name)
    {
        if (string.IsNullOrWhiteSpace(value) || value is "." or ".." || value.Any(c => c is < ' ' or '\x7f' or '/' or '\\' or '?' or '#')
            || Regex.IsMatch(value, "%(2e|2f|5c)", RegexOptions.IgnoreCase))
        {
            throw new GigstackException($"`{name}` is not a valid identifier: it is empty or has characters that would change the path.");
        }
        return Uri.EscapeDataString(value);
    }

    private static HttpClient CreateClient()
    {
        // No redirects: the key only travels to the configured server.
#if NET8_0_OR_GREATER
        var handler = new SocketsHttpHandler { AllowAutoRedirect = false, UseCookies = false, PooledConnectionLifetime = TimeSpan.FromMinutes(5) };
#else
        // .NET Framework allows only 2 connections at a time; the other calls would time out waiting in line.
        var handler = new HttpClientHandler { AllowAutoRedirect = false, UseCookies = false, MaxConnectionsPerServer = 100 };
#endif
        return new HttpClient(handler) { Timeout = Timeout.InfiniteTimeSpan };
    }

    private static string CheckBaseUrl(string value)
    {
        value = value.Trim();
        if (!Uri.TryCreate(value, UriKind.Absolute, out var url)) throw new GigstackException($"The API address is not valid: {value}");
        if (url.UserInfo.Length > 0 || url.Query.Length > 0 || url.Fragment.Length > 0)
        {
            throw new GigstackException("The API address must not have a user, parameters or a fragment.");
        }
        if (url.Scheme != "https" && !(url.Scheme == "http" && url.IsLoopback)) throw new GigstackException("The API address must use https.");
        return value.TrimEnd('/');
    }

    /// <summary>A key on an operation that ignores it would give a false sense of safety, and repeating it could stamp or charge twice.</summary>
    private static void CheckIdempotency(Call call, RequestOptions options)
    {
        var key = options.IdempotencyKey ?? options.Headers?.FirstOrDefault(h => string.Equals(h.Key, "Idempotency-Key", StringComparison.OrdinalIgnoreCase)).Value;
        if (key is not null && !call.KeyHeader)
        {
            throw new GigstackException($"{call.Method} {call.Path} does not read `IdempotencyKey`. If the operation supports it, send `idempotency_key` in the body.");
        }
        if (key is not null && !Regex.IsMatch(key, @"^[A-Za-z0-9._:-]{8,128}\z"))
        {
            throw new GigstackException("`IdempotencyKey` must have 8 to 128 letters, numbers or the symbols . _ : -");
        }
        if (options.RetryWrites && !call.IsRead && key is null) throw new GigstackException("`RetryWrites` needs an `IdempotencyKey`; without it, a retry could stamp or charge twice.");
    }

    private void AddHeaders(HttpRequestMessage request, Call call, RequestOptions options)
    {
        request.Headers.TryAddWithoutValidation("Accept", "application/json");
        foreach (var header in options.Headers ?? new Dictionary<string, string>())
        {
            // An empty header protects nothing, and a line break could smuggle in another request.
            if (string.IsNullOrWhiteSpace(header.Value) || header.Value.Any(c => c is < ' ' or > '~'))
            {
                throw new GigstackException($"The header {header.Key} is empty or has characters that are not valid. Use plain letters, numbers and common symbols.");
            }
            if (!Convert(() => request.Headers.Remove(header.Key) | request.Headers.TryAddWithoutValidation(header.Key, header.Value)))
            {
                throw new GigstackException($"The header {header.Key} cannot be changed.");
            }
        }
        if (options.IdempotencyKey is not null)
        {
            request.Headers.Remove("Idempotency-Key");
            request.Headers.TryAddWithoutValidation("Idempotency-Key", options.IdempotencyKey);
        }
        request.Headers.Remove("User-Agent");
        request.Headers.TryAddWithoutValidation("User-Agent", UserAgent);
        request.Headers.Authorization = call.Public ? null : new AuthenticationHeaderValue("Bearer", _apiKey);
        // With `Expect`, .NET Framework may send a write twice.
        request.Headers.ExpectContinue = false;
    }

    private static HttpContent Content(Call call, byte[]? json)
    {
        if (call.Kind == BodyKind.Multipart) return Convert(() => Multipart(call.Body as Input));
        if (call.Kind == BodyKind.Form)
        {
            var fields = Convert(() => JsonSerializer.SerializeToNode(call.Body, call.Body!.GetType(), Json)) as JsonObject ?? new JsonObject();
            json = Encoding.UTF8.GetBytes(string.Join("&", fields.Where(f => f.Value is not null).Select(f => Pair(f.Key, Scalar(f.Value)))));
        }
        var content = new ByteArrayContent(json ?? Array.Empty<byte>());
        if (json is not null) content.Headers.ContentType = new MediaTypeHeaderValue(call.Kind == BodyKind.Form ? "application/x-www-form-urlencoded" : "application/json");
        return content;
    }

    private static MultipartFormDataContent Multipart(Input? body)
    {
        var form = new MultipartFormDataContent();
        foreach (var field in body ?? Enumerable.Empty<KeyValuePair<string, object?>>())
        {
            if (field.Value is null) continue;
            if (field.Value is FileUpload file)
            {
                var content = new ByteArrayContent(file.Data);
                content.Headers.TryAddWithoutValidation("Content-Type", Clean(file.ContentType));
                content.Headers.ContentDisposition = new ContentDispositionHeaderValue("form-data")
                {
                    Name = Quote(field.Key), FileName = Quote(file.FileName), FileNameStar = Clean(file.FileName),
                };
                form.Add(content);
            }
            else
            {
                var node = JsonSerializer.SerializeToNode(field.Value, field.Value.GetType(), Json);
                form.Add(new StringContent(node is JsonValue ? Scalar(node) : node!.ToJsonString()), Quote(field.Key));
            }
        }
        return form;
    }

    private static string Clean(string value) => Regex.Replace(value, "[\r\n]", " ");

    private static string Quote(string value) => "\"" + Clean(value).Replace("\"", "%22") + "\"";

    private string Url(Call call, RequestOptions options)
    {
        var pairs = new List<KeyValuePair<string, string>>();
        var node = call.Query is null ? null : Convert(() => JsonSerializer.SerializeToNode(call.Query, call.Query.GetType(), QueryJson)) as JsonObject;
        if (call.Query is not null && node is null) throw new GigstackException("The filters must be an object with names and values.");
        foreach (var entry in node ?? new JsonObject())
        {
            switch (entry.Value)
            {
                case null:
                    break;
                case JsonArray list:
                    // Without this error the whole list would come back, as if there were no filter.
                    if (list.Count == 0) throw new GigstackException($"The filter `{entry.Key}` is empty.");
                    Add(entry.Key, string.Join(",", list.Select(Scalar)));
                    break;
                case JsonObject group:
                    foreach (var item in group)
                    {
                        if (item.Value is not null) Add(entry.Key == "metadata" ? $"metadata.{item.Key}" : $"{entry.Key}[{item.Key}]", Scalar(item.Value));
                    }
                    break;
                default:
                    Add(entry.Key, Scalar(entry.Value));
                    break;
            }
        }
        // Public operations have no account, so the team of the client does not apply to them.
        var team = options.Team ?? (call.Public ? null : _team);
        if (team is not null)
        {
            // If it were ignored, the call would act on your own account.
            if (!call.Team) throw new GigstackException($"{call.Method} {call.Path} cannot act on another team. Use a client without a team.");
            if (pairs.Any(p => p.Key == "team" && p.Value != team)) throw new GigstackException("The call has two different teams.");
            pairs.RemoveAll(p => p.Key == "team");
            Add("team", team);
        }
        var text = string.Join("&", pairs.Select(p => Pair(p.Key, p.Value)));
        return _baseUrl + call.Path + (text.Length > 0 ? "?" + text : "");

        void Add(string key, string value) => pairs.Add(new KeyValuePair<string, string>(key, value));
    }

    private static string Pair(string name, string value) => $"{Uri.EscapeDataString(name)}={Uri.EscapeDataString(value)}";

    /// <summary>Text of a JSON value: strings without quotes; numbers and booleans, as they are.</summary>
    internal static string Scalar(JsonNode? node) =>
        node is JsonValue value && value.TryGetValue<JsonElement>(out var element) && element.ValueKind == JsonValueKind.String
            ? element.GetString()!
            : node is JsonValue text && text.TryGetValue<string>(out var plain) ? plain : node?.ToJsonString() ?? "";

    private static TimeSpan Backoff(int attempt)
    {
        double random;
        lock (Jitter) random = Jitter.NextDouble();
        return TimeSpan.FromSeconds(Math.Min(8, 0.5 * Math.Pow(2, attempt)) * (0.5 + random / 2));
    }

    /// <summary>In filters, dates with time are sent as a timestamp.</summary>
    private sealed class EpochConverter : JsonConverter<DateTime>
    {
        public override DateTime Read(ref Utf8JsonReader reader, Type type, JsonSerializerOptions options) => throw new NotSupportedException();

        public override void Write(Utf8JsonWriter writer, DateTime value, JsonSerializerOptions options) =>
            writer.WriteNumberValue(new DateTimeOffset(value).ToUnixTimeMilliseconds());
    }

    private sealed class EpochOffsetConverter : JsonConverter<DateTimeOffset>
    {
        public override DateTimeOffset Read(ref Utf8JsonReader reader, Type type, JsonSerializerOptions options) => throw new NotSupportedException();

        public override void Write(Utf8JsonWriter writer, DateTimeOffset value, JsonSerializerOptions options) => writer.WriteNumberValue(value.ToUnixTimeMilliseconds());
    }
}
