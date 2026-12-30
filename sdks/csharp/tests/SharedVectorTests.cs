using System;
using System.Linq;
using System.Text;
using System.Text.Json.Nodes;
using System.Threading.Tasks;
using Xunit;

namespace Gigstack.Tests;

/// <summary>The cases every SDK shares, in <c>spec/test-vectors.json</c>.</summary>
public sealed class SharedVectorTests : IDisposable
{
    private readonly MockServer _server = new();
    private readonly JsonNode _vectors = ParityTests.Spec("test-vectors.json");

    public void Dispose() => _server.Dispose();

    private GigstackClient Client() => new(new GigstackOptions { ApiKey = "key", BaseUrl = _server.Url, MaxRetries = 0 });

    [Fact]
    public async Task Errors()
    {
        foreach (var vector in _vectors["error_shapes"]!.AsArray())
        {
            var status = (int)vector!["status"]!;
            _server.Reply = (_, _) => new Reply { Status = status, Body = vector["body"]!.ToJsonString() };
            var error = await Assert.ThrowsAnyAsync<GigstackApiException>(() => Client().Invoices.CreateIncomeAsync(new()));
            var name = (string)vector["expected_class"]!;
            Assert.Equal(name == "ApiError" ? nameof(GigstackApiException) : name.Replace("Error", "Exception"), error.GetType().Name);
            Assert.Equal((status, (string?)vector["expected_code"]), (error.Status, error.Code));
            if (vector["expected_message_contains"] is { } text) Assert.Contains((string)text!, error.Message);
            if (vector["expected_retryable"] is { } retryable) Assert.Equal((bool)retryable, ((RateLimitException)error).Retryable);
            Assert.Equal(status == 200, error.MayHaveCompleted);
        }
    }

    [Fact]
    public async Task Security()
    {
        var security = _vectors["security"]!;
        foreach (var id in Texts("invalid_path_params")) await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.RetrieveAsync(id));
        foreach (var url in Texts("invalid_base_urls")) Assert.Throws<GigstackException>(() => new GigstackClient(new GigstackOptions { ApiKey = "key", BaseUrl = url }));
        foreach (var url in Texts("valid_base_urls")) _ = new GigstackClient(new GigstackOptions { ApiKey = "key", BaseUrl = url });
        foreach (var key in Texts("invalid_idempotency_keys"))
        {
            await Assert.ThrowsAsync<GigstackException>(() => Client().Invoices.CreateIncomeBatchAsync(new(), new() { IdempotencyKey = key }));
        }
        Assert.Empty(_server.Calls);
        foreach (var key in Texts("valid_idempotency_keys"))
        {
            await Client().Invoices.CreateIncomeBatchAsync(new(), new() { IdempotencyKey = key });
            Assert.Equal(key, _server.Calls.Last().Headers["Idempotency-Key"]);
        }

        string[] Texts(string name) => security[name]!.AsArray().Select(t => (string)t!).ToArray();
    }

    [Fact]
    public void Webhooks()
    {
        var standard = _vectors["webhooks"]!["scheme_a_standard"]!;
        foreach (var (signature, now, valid) in new[]
        {
            ("expected_signature", "valid_now", true), ("rotated_signature_header", "valid_now", true),
            ("invalid_signature", "valid_now", false), ("expected_signature", "expired_now", false),
        })
        {
            JsonNode Verify() => WebhookSignature.Verify(Encoding.UTF8.GetBytes((string)standard["payload"]!),
                name => (string?)(name == "Webhook-Signature" ? standard[signature] : standard["headers"]![name]), (string)standard["secret"]!, null,
                DateTimeOffset.FromUnixTimeSeconds((long)standard[now]!));
            if (valid) Assert.Equal("invoice.created", (string?)Verify()["type"]);
            else Assert.Throws<WebhookSignatureException>(Verify);
        }

        var legacy = _vectors["webhooks"]!["scheme_b_legacy"]!;
        JsonNode Legacy(string signature) => WebhookSignature.VerifyLegacy(Encoding.UTF8.GetBytes((string)legacy["payload"]!), _ => (string?)legacy[signature], (string)legacy["secret"]!);
        Assert.Equal("sat.invoice.synced", (string?)Legacy("expected_signature")["event"]);
        Assert.Throws<WebhookSignatureException>(() => Legacy("invalid_signature"));
    }
}
