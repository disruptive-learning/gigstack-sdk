using System;
using System.Linq;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;

namespace Gigstack;

/// <summary>Base error of the SDK.</summary>
public class GigstackException : Exception
{
    /// <summary>Creates the error.</summary>
    public GigstackException(string message, Exception? innerException = null) : base(message, innerException) { }

    internal GigstackException(string message, bool mayHaveCompleted, Exception? innerException = null) : base(message, innerException) =>
        MayHaveCompleted = mayHaveCompleted;

    /// <summary>
    /// <c>true</c> if the operation may have completed in spite of the error. Look for the document before you
    /// repeat it: repeating blindly may stamp or charge twice.
    /// </summary>
    public bool MayHaveCompleted { get; }
}

/// <summary>There was no answer from the API. Check <see cref="GigstackException.MayHaveCompleted"/> before you repeat the call.</summary>
public class GigstackConnectionException : GigstackException
{
    internal GigstackConnectionException(string message, bool mayHaveCompleted, Exception? innerException) : base(message, mayHaveCompleted, innerException) { }
}

/// <summary>The API did not answer within the time limit.</summary>
public sealed class GigstackTimeoutException : GigstackConnectionException
{
    internal GigstackTimeoutException(string message, bool mayHaveCompleted, Exception? innerException) : base(message, mayHaveCompleted, innerException) { }
}

/// <summary>The signature of a webhook is not valid.</summary>
public sealed class WebhookSignatureException : GigstackException
{
    internal WebhookSignatureException(string message, Exception? innerException = null) : base(message, innerException) { }
}

/// <summary>The API answered with an error.</summary>
public class GigstackApiException : GigstackException
{
    internal GigstackApiException(ApiErrorInfo info) : base(info.Message, info.MayHaveCompleted) => Info = info;

    private protected ApiErrorInfo Info { get; }

    /// <summary>HTTP status.</summary>
    public int Status => Info.Status;

    /// <summary>Stable error code, when the API sends it.</summary>
    public string? Code => Info.Code;

    /// <summary>
    /// Detail of the error, when the API sends it. When a stamp is rejected it is an object with <c>code</c>,
    /// <c>retryable</c> and, if the invoice already existed, <c>duplicate</c> and <c>uuid</c>.
    /// </summary>
    public JsonNode? Details => Info.Details;

    /// <summary>The whole answer, as text.</summary>
    public string Body => Info.Body;

    /// <summary>Identifier of the request, when the API sends it.</summary>
    public string? RequestId => Info.RequestId;

    /// <summary>The errors of the API come in several shapes; here they become one.</summary>
    internal static GigstackApiException From(int status, string body, string? requestId, TimeSpan? retryAfter, bool write)
    {
        JsonObject? root = null;
        try
        {
            root = JsonNode.Parse(body) as JsonObject;
            // .NET does not check for repeated names until they are read; this does it at once.
            _ = (root?["error"] as JsonObject)?.Count + (root?["message"] as JsonObject)?.Count;
        }
        catch (Exception error) when (error is System.Text.Json.JsonException or ArgumentException)
        {
            // The answer is not JSON, for example an error page of the server.
            root = null;
        }
        // Rejected stamps come inside `message`, as an object.
        var message = root?["message"];
        var inner = root?["error"] as JsonObject ?? message as JsonObject;
        var label = Text(root?["error"]);
        var description = Text(root?["error_description"]);
        var reason = Text(inner?["message"]) ?? Text(message) ?? Text(inner?["error"]) ?? description ?? label
            ?? (status is >= 300 and < 400 ? "The API tried to redirect the call; it was not followed to protect the key" : "The API answered with an error");
        var code = Text(inner?["code"]) ?? (inner?["code"] is JsonValue number ? number.ToString() : null)
            ?? (label is not null && Regex.IsMatch(label, @"^[A-Za-z0-9_.:-]+\z") ? label : Text(root?["code"]));
        var details = inner?["details"] ?? root?["errors"] ?? root?["details"] ?? (message is JsonObject or JsonArray ? message : null)
            ?? (label is not null ? root?["data"] : null) ?? (description != reason ? root?["error_description"] : null);
        var summary = details is JsonArray list
            ? string.Join("; ", list.Take(5).Select(Describe).Where(d => d.Length > 0))
            : Text(details) ?? (label == reason || label == code ? null : label);
        var unclear = code is "STAMP_NEEDS_REVIEW" or "PAC_OUTCOME_UNKNOWN" or "idempotency_in_progress" || status < 400 || (status >= 500 && code != "PAC_UNAVAILABLE");
        var info = new ApiErrorInfo
        {
            Status = status, Message = $"{status} {reason}{(string.IsNullOrEmpty(summary) ? "" : $" ({summary})")}", Code = code, Details = details, Body = body,
            RequestId = requestId, RetryAfter = retryAfter, MayHaveCompleted = write && unclear,
        };
        return status switch
        {
            400 or 422 => new ValidationException(info),
            401 => new AuthenticationException(info),
            403 => new PermissionException(info),
            404 => new NotFoundException(info),
            409 => new ConflictException(info),
            423 => new LockedException(info),
            429 => new RateLimitException(info),
            >= 500 => new ServerException(info),
            _ => new GigstackApiException(info),
        };
    }

    private static string Describe(JsonNode? item) => item is JsonObject entry
        ? string.Join(": ", new[] { Text(entry["path"]), Text(entry["message"]) }.Where(t => t is not null))
        : Text(item) ?? "";

    private static string? Text(JsonNode? node) => node is JsonValue value && value.TryGetValue<string>(out var text) && text.Length > 0 ? text : null;
}

internal sealed class ApiErrorInfo
{
    public int Status { get; set; }
    public string Message { get; set; } = "";
    public string? Code { get; set; }
    public JsonNode? Details { get; set; }
    public string Body { get; set; } = "";
    public string? RequestId { get; set; }
    public TimeSpan? RetryAfter { get; set; }
    public bool MayHaveCompleted { get; set; }
}

/// <summary>400 or 422: the values are not valid, or the SAT rejected the document. Check <see cref="GigstackApiException.Details"/>.</summary>
public sealed class ValidationException : GigstackApiException { internal ValidationException(ApiErrorInfo info) : base(info) { } }

/// <summary>401: the key is missing, not valid or expired.</summary>
public sealed class AuthenticationException : GigstackApiException { internal AuthenticationException(ApiErrorInfo info) : base(info) { } }

/// <summary>403: check the plan, the mode and the team of the key.</summary>
public sealed class PermissionException : GigstackApiException { internal PermissionException(ApiErrorInfo info) : base(info) { } }

/// <summary>404: the resource does not exist for this key.</summary>
public sealed class NotFoundException : GigstackApiException { internal NotFoundException(ApiErrorInfo info) : base(info) { } }

/// <summary>409: the operation conflicts with the current state.</summary>
public sealed class ConflictException : GigstackApiException { internal ConflictException(ApiErrorInfo info) : base(info) { } }

/// <summary>423: the team is frozen and does not accept writes.</summary>
public sealed class LockedException : GigstackApiException { internal LockedException(ApiErrorInfo info) : base(info) { } }

/// <summary>429: a limit was reached.</summary>
public sealed class RateLimitException : GigstackApiException
{
    internal RateLimitException(ApiErrorInfo info) : base(info) { }

    /// <summary>How long to wait, when the API says it.</summary>
    public TimeSpan? RetryAfter => Info.RetryAfter;

    /// <summary><c>false</c> if waiting does not help, because a limit of the plan or of the credits was reached.</summary>
    public bool Retryable => Code?.ToLowerInvariant() is not ("credit_limit" or "test_stamp_limit" or "daily_limit_exceeded");
}

/// <summary>5xx: error of the server.</summary>
public sealed class ServerException : GigstackApiException { internal ServerException(ApiErrorInfo info) : base(info) { } }
