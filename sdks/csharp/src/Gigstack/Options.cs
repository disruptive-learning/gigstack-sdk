using System;
using System.Collections.Generic;
using System.Net.Http;

namespace Gigstack;

/// <summary>Client configuration.</summary>
public sealed class GigstackOptions
{
    private string? _team;

    /// <summary>API key. If you do not pass it, it is read from <c>GIGSTACK_API_KEY</c>. Public operations work without it.</summary>
    public string? ApiKey { get; set; }

    /// <summary>If you do not pass it, it is read from <c>GIGSTACK_BASE_URL</c> or the public API is used.</summary>
    public string? BaseUrl { get; set; }

    /// <summary>gigstack Connect: the team every call acts on. If you do not pass it, it is read from <c>GIGSTACK_TEAM</c>. To use your own account, leave it unset.</summary>
    public string? Team { get => _team; set => _team = Core.CheckTeam(value); }

    /// <summary>Time limit per attempt. By default, a little longer than what the API may take on each operation: from 35 seconds to 9 minutes, usually 65 seconds.</summary>
    public TimeSpan? Timeout { get; set; }

    /// <summary>Automatic retries of reads (GET).</summary>
    public int MaxRetries { get; set; } = 2;

    /// <summary>
    /// Your own <see cref="System.Net.Http.HttpClient"/>, for example to use a proxy. Configure it without
    /// automatic redirects and with a <c>Timeout</c> longer than <see cref="Timeout"/>.
    /// </summary>
    public HttpClient? HttpClient { get; set; }
}

/// <summary>Options of a single call.</summary>
public sealed class RequestOptions
{
    private string? _team;

    /// <summary>gigstack Connect: the team this call acts on. To use your own account, leave it unset.</summary>
    public string? Team { get => _team; set => _team = Core.CheckTeam(value); }

    /// <summary>Time limit per attempt.</summary>
    public TimeSpan? Timeout { get; set; }

    /// <summary>Automatic retries of this call.</summary>
    public int? MaxRetries { get; set; }

    /// <summary>Extra headers.</summary>
    public IDictionary<string, string>? Headers { get; set; }

    /// <summary>Unique identifier of the operation. Only for the operations that read the <c>Idempotency-Key</c> header.</summary>
    public string? IdempotencyKey { get; set; }

    /// <summary>Also retry this write when the API is busy or unavailable (429, 502, 503, 504). Needs <see cref="IdempotencyKey"/>.</summary>
    public bool RetryWrites { get; set; }
}
