using System;
using System.Collections.Generic;
using System.Linq;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;
using System.Threading;
using System.Threading.Tasks;
using Xunit;

namespace Gigstack.Tests;

public sealed class GigstackClientTests : IDisposable
{
    private const string Key = "test.key";
    private readonly MockServer _server = new();

    public void Dispose() => _server.Dispose();

    private GigstackOptions Options(int retries = 2, int timeout = 20_000) =>
        new() { ApiKey = Key, BaseUrl = _server.Url, MaxRetries = retries, Timeout = TimeSpan.FromMilliseconds(timeout) };

    private GigstackClient Client() => new(Options());

    private void Answer(int status, string body) => _server.Reply = (_, _) => new Reply { Status = status, Body = body };

    private Seen Last => _server.Calls[_server.Calls.Count - 1];

    [Fact]
    public async Task SendsJsonAndReturnsTheData()
    {
        Answer(201, "{\"data\":{\"id\":\"client_1\"},\"message\":\"ok\"}");
        var client = await Client().Clients.CreateAsync(new() { Name = "Peña", Email = "a@b.mx", ["new_field"] = 1, ["empty"] = null });
        Assert.Equal("client_1", (string?)client["id"]);
        Same("{\"name\":\"Peña\",\"email\":\"a@b.mx\",\"new_field\":1,\"empty\":null}", Last.Text);
        Assert.Equal("application/json", Last.Headers["Content-Type"]);
        Assert.Equal("ok", (string?)(await Client().RequestAsync("POST", "/clients", body: new { name = "Peña" }))["message"]);
        // Without `data`, the whole answer comes back, so nothing is lost.
        Answer(200, "{\"data\":null,\"message\":\"deleted\"}");
        Assert.Equal("deleted", (string?)(await Client().Clients.DeleteAsync("c"))["message"]);
        Answer(200, "");
        Assert.Empty((await Client().Clients.DeleteAsync("c")).AsObject());
        Answer(200, "not json");
        Assert.Contains("did complete", (await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.CreateAsync(new()))).Message);
        Answer(200, "{}");
        await Client().Users.ExecutePasswordResetAsync("u", "o");
        Assert.Equal(("application/json", "{}"), (Last.Headers["Content-Type"], Last.Text));
    }

    private static void Same(string expected, string actual) => Assert.True(JsonNode.DeepEquals(JsonNode.Parse(expected), JsonNode.Parse(actual)), actual);

    [Fact]
    public async Task SendsNestedDataAndAmounts()
    {
        await Client().Invoices.CreateIncomeAsync(new()
        {
            Client = new() { ["id"] = "c1" }, ExchangeRate = 17.123456m, ["items"] = new[] { new Dictionary<string, object?> { ["unit_price"] = 1234.50m } },
            ["at"] = DateTimeOffset.FromUnixTimeSeconds(0),
        });
        Assert.Equal("{\"client\":{\"id\":\"c1\"},\"exchange_rate\":17.123456,\"items\":[{\"unit_price\":1234.50}],\"at\":\"1970-01-01T00:00:00+00:00\"}", Last.Text);
    }

    [Fact]
    public async Task Filters()
    {
        await Client().Clients.ListAsync(new()
        {
            Limit = 5, Next = null, Metadata = new Dictionary<string, object?> { ["external_id"] = "a b" },
            Created = new() { Gte = new DateTimeOffset(2024, 12, 1, 0, 0, 0, TimeSpan.Zero), Lt = "2025-01-01", Lte = new DateTime(2024, 12, 1, 0, 0, 0, DateTimeKind.Utc) },
        });
        Assert.Equal("limit=5&metadata.external_id=a%20b&created%5Bgte%5D=1733011200000&created%5Blt%5D=2025-01-01&created%5Blte%5D=1733011200000", Last.Query);
        await Client().Clients.SearchAsync(new() { Q = "ana", ["fields"] = new[] { "name", "email" } });
        Assert.Equal("q=ana&fields=name%2Cemail", Last.Query);
        await Client().SatLists.CheckRfcAsync("XAXX010101000", new() { RiskyOnly = true });
        Assert.Equal("risky_only=true", Last.Query);
    }

    [Fact]
    public async Task Team()
    {
        var other = Client().WithTeam("team_2");
        await other.Invoices.ListIncomeAsync();
        Assert.Equal("team=team_2", Last.Query);
        await other.Clients.RetrieveAsync("c", options: new() { Team = "team_3" });
        Assert.Equal("team=team_3", Last.Query);
        var before = _server.Calls.Count;
        await Assert.ThrowsAsync<GigstackException>(() => other.Payroll.ListReceiptsAsync());
        await Assert.ThrowsAsync<GigstackException>(() => Client().Payroll.ListReceiptsAsync(options: new() { Team = "t" }));
        await Assert.ThrowsAsync<GigstackException>(() => Client().Pricing.GetAsync(options: new() { Team = "t" }));
        await Assert.ThrowsAsync<GigstackException>(() => other.RequestAsync("GET", "/clients", new { team = "team_9" }));
        Assert.Throws<GigstackException>(() => Client().WithTeam(null!));
        Assert.Throws<GigstackException>(() => Client().WithTeam(" "));
        Assert.Throws<GigstackException>(() => new RequestOptions { Team = null });
        Assert.Throws<GigstackException>(() => new GigstackOptions { Team = "" });
        Assert.Equal(before, _server.Calls.Count);
        await other.Pricing.GetAsync();
        Assert.Equal("", Last.Query);
    }

    [Fact]
    public async Task Pagination()
    {
        var cases = new (string Query, string Field, Func<GigstackClient, IAsyncEnumerable<JsonNode>> List)[]
        {
            ("next=c", "\"next\":\"c\",\"without\":1", c => c.Receipts.ListAutoPagingAsync()),
            ("page=2", "\"page\":1", c => c.Payments.ListAutoPagingAsync(new() { Metadata = new Dictionary<string, object?> { ["a"] = 1 } })),
            ("next=b", "\"next\":\"b\"", c => c.Clients.ListAutoPagingAsync(new() { Limit = 2 })),
            ("cursor=z", "\"next_cursor\":\"z\"", c => c.Webhooks.ListAutoPagingAsync()),
            ("starting_after=z", "\"next\":\"z\"", c => c.SatBulkDownload.ListSatInvoicesAutoPagingAsync()),
            ("page=2", "\"page\":1", c => c.Clients.ListAutoPagingAsync(new() { Metadata = new Dictionary<string, object?> { ["a"] = 1 } })),
            ("next=b", "\"next\":\"b\"", c => c.Payments.ListRegisterBatchItemsAutoPagingAsync("batch")),
            ("cursor=z", "\"cursor\":\"z\"", c => c.Billing.ListHistoryAutoPagingAsync("team")),
            ("page=2", "\"without\":1,\"total\":3,\"limit\":2,\"page\":1", c => c.Invoices.ListErrorsAutoPagingAsync()),
            ("page=2", "\"without\":1,\"found\":3,\"per_page\":2,\"page\":1", c => c.Clients.SearchAutoPagingAsync(new() { Q = "a" })),
        };
        foreach (var test in cases)
        {
            _server.Reply = (call, _) => new Reply
            {
                Body = Wrap(call, call.Query.Contains(test.Query) ? "{\"data\":[{\"n\":3}],\"page\":2,\"total\":3,\"found\":3,\"limit\":2,\"per_page\":2}"
                    : "{\"data\":[{\"n\":1},{\"n\":2}]," + (test.Field.Contains("without") ? "" : "\"has_more\":true,") + test.Field + "}"),
            };
            var list = test.List(Client());
            Assert.Equal(new[] { 1, 2, 3 }, await Collect(list));
            Assert.Equal(new[] { 1, 2, 3 }, await Collect(list));
        }
    }

    /// <summary>In batches and in the billing history, the list and its cursor come inside `data`.</summary>
    private static string Wrap(Seen call, string page) => call.Path.EndsWith("/items") || call.Path.Contains("/billing") ? "{\"success\":true,\"data\":" + page + "}" : page;

    private static async Task<List<int>> Collect(IAsyncEnumerable<JsonNode> items, List<int>? found = null)
    {
        found ??= new List<int>();
        await foreach (var item in items) found.Add((int?)item["n"] ?? 0);
        return found;
    }

    [Fact]
    public async Task IncompleteListsFail()
    {
        foreach (var page in new[]
        {
            "\"data\":[{}],\"has_more\":true,\"next\":null", "\"data\":[{}],\"has_more\":true,\"next\":\"same\"", "\"data\":[{}],\"has_more\":true,\"page\":1",
            "\"data\":[{}],\"has_more\":false,\"truncated\":true", "\"message\":\"odd\"", "\"data\":{}",
        })
        {
            Answer(200, "{" + page + "}");
            var found = new List<int>();
            Assert.Contains("incomplete", (await Assert.ThrowsAsync<GigstackException>(() => Collect(Client().Services.ListAutoPagingAsync(), found))).Message);
            Assert.Equal(page.Contains("[{}"), found.Count > 0);
        }
    }

    [Fact]
    public async Task StampErrorsKeepTheirDetails()
    {
        Answer(400, "{\"message\":{\"error\":\"Ya existe un comprobante\",\"code\":\"INVALID_INVOICE\",\"retryable\":false,\"duplicate\":true,\"uuid\":\"0F8F\"}}");
        var duplicate = await Assert.ThrowsAsync<ValidationException>(() => Client().Invoices.CreateIncomeAsync(new()));
        Assert.Equal(("400 Ya existe un comprobante", "INVALID_INVOICE", "0F8F", false), (duplicate.Message, duplicate.Code, (string?)duplicate.Details!["uuid"], duplicate.MayHaveCompleted));
        Answer(400, "{\"message\":[\"motive must be valid\"]}");
        Assert.Contains("motive must be valid", (await Assert.ThrowsAsync<ValidationException>(() => Client().Clients.DeleteAsync("c"))).Message);
    }

    [Theory]
    [InlineData(503, "PAC_OUTCOME_UNKNOWN", true)]
    [InlineData(503, "PAC_UNAVAILABLE", false)]
    [InlineData(409, "STAMP_NEEDS_REVIEW", true)]
    [InlineData(409, "idempotency_in_progress", true)]
    [InlineData(409, "otro", false)]
    [InlineData(500, "invoice_save_error", true)]
    [InlineData(504, "x", true)]
    [InlineData(429, "x", false)]
    public async Task SaysWhenAFailedWriteMayHaveCompleted(int status, string code, bool expected)
    {
        Answer(status, "{\"message\":{\"error\":\"x\",\"code\":\"" + code + "\"}}");
        Assert.Equal(expected, (await Assert.ThrowsAnyAsync<GigstackApiException>(() => Client().Invoices.CreateIncomeAsync(new()))).MayHaveCompleted);
        Assert.False((await Assert.ThrowsAnyAsync<GigstackApiException>(() => Client().Clients.ListAsync(options: new() { MaxRetries = 0 }))).MayHaveCompleted);
    }

    [Fact]
    public async Task RejectsHeadersThatAreNotSafe()
    {
        foreach (var bad in new[] { "", " ", "batch-001\r\nX: 1", "batch-001\n", "batch-ñ-001", "short" })
        {
            await Assert.ThrowsAsync<GigstackException>(() => Client().Payments.CreateRegisterBatchAsync(new(), new() { IdempotencyKey = bad }));
            if (bad != "short") await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.ListAsync(options: new() { Headers = new Dictionary<string, string> { ["X-Test"] = bad } }));
            await Assert.ThrowsAsync<GigstackException>(() => Client().Payments.CreateRegisterBatchAsync(new(), new() { Headers = new Dictionary<string, string> { ["idempotency-key"] = bad } }));
        }
        foreach (var name in new[] { "Content-Type", "with space", "" })
        {
            await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.ListAsync(options: new() { Headers = new Dictionary<string, string> { [name] = "x" } }));
        }
        Assert.Empty(_server.Calls);
    }

    [Fact]
    public async Task RejectsFiltersThatWouldBeIgnored()
    {
        foreach (var query in new object[] { "limit=5", new[] { 1 }, new { ids = Array.Empty<string>() } })
        {
            await Assert.ThrowsAsync<GigstackException>(() => Client().RequestAsync("GET", "/clients", query));
        }
        await Assert.ThrowsAsync<GigstackException>(() => Client().RequestAsync("GET", "/clients", body: new { limit = 5 }));
        Assert.Empty(_server.Calls);
    }

    [Fact]
    public async Task UnreadableAnswers()
    {
        Answer(400, "{\"message\":\"a\",\"message\":\"b\"}");
        Assert.Equal(400, (await Assert.ThrowsAsync<ValidationException>(() => Client().Clients.CreateAsync(new()))).Status);
        Answer(200, "not json");
        Assert.True((await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.CreateAsync(new()))).MayHaveCompleted);
        Answer(200, "\uFEFF{\"data\":1}");
        Assert.Equal(1, (int?)await Client().Clients.RetrieveAsync("c"));
    }

    [Fact]
    public async Task RetriesReadsNeverWrites()
    {
        _server.Reply = (_, n) => n < 3 ? new Reply { Status = 503, Headers = { ["Retry-After"] = "0" } } : new Reply { Body = "{\"data\":\"ok\"}" };
        Assert.Equal("ok", (string?)await Client().Clients.RetrieveAsync("c"));
        Assert.Equal(3, _server.Calls.Count);
        foreach (var status in new[] { 429, 500, 503 })
        {
            _server.Calls.Clear();
            _server.Reply = (_, _) => new Reply { Status = status, Headers = { ["Retry-After"] = "0" } };
            await Assert.ThrowsAnyAsync<GigstackApiException>(() => Client().Invoices.CreateIncomeAsync(new(), options: new() { MaxRetries = 5 }));
            Assert.Single(_server.Calls);
        }
    }

    [Fact]
    public async Task RetriesAWriteOnlyWhenAskedAndSafe()
    {
        var safe = new RequestOptions { IdempotencyKey = "batch-0001", RetryWrites = true };
        foreach (var (status, calls) in new[] { (429, 3), (502, 3), (503, 3), (504, 3), (500, 1), (400, 1) })
        {
            _server.Calls.Clear();
            _server.Reply = (_, _) => new Reply { Status = status, Headers = { ["Retry-After"] = "0" } };
            await Assert.ThrowsAnyAsync<GigstackApiException>(() => Client().Invoices.CreateIncomeBatchAsync(new(), safe));
            Assert.Equal(calls, _server.Calls.Count);
        }
        _server.Calls.Clear();
        _server.Reply = (_, _) => new Reply { Drop = true };
        await Assert.ThrowsAsync<GigstackConnectionException>(() => Client().Invoices.CreateIncomeBatchAsync(new(), safe));
        Assert.Single(_server.Calls);
        await Assert.ThrowsAsync<GigstackException>(() => Client().Invoices.CreateIncomeBatchAsync(new(), new() { RetryWrites = true }));
        await Assert.ThrowsAsync<GigstackException>(() => Client().Invoices.CreateIncomeAsync(new(), safe));
        Assert.Single(_server.Calls);
    }

    [Theory]
    [InlineData("credit_limit", 1)]
    [InlineData("TEST_STAMP_LIMIT", 1)]
    [InlineData("rate_limited", 3)]
    public async Task DoesNotInsistWhenTheLimitIsNotTemporary(string code, int calls)
    {
        _server.Reply = (_, _) => new Reply { Status = 429, Body = "{\"error\":{\"code\":\"" + code + "\",\"message\":\"x\"}}", Headers = { ["Retry-After"] = "0" } };
        var error = await Assert.ThrowsAsync<RateLimitException>(() => Client().Clients.ListAsync());
        Assert.Equal((calls > 1, TimeSpan.Zero, calls), (error.Retryable, error.RetryAfter, _server.Calls.Count));
    }

    [Fact]
    public async Task DoesNotRepeatAWriteWhenAReusedConnectionDies()
    {
        _server.Reply = (_, n) => new Reply { Drop = n > 1 };
        var client = Client();
        await client.Clients.ListAsync();
        Assert.True((await Assert.ThrowsAsync<GigstackConnectionException>(() => client.Invoices.CreateIncomeAsync(new()))).MayHaveCompleted);
        Assert.Equal(2, _server.Calls.Count);
        _server.Reply = (_, n) => new Reply { Drop = n > 3 };
        await client.Clients.ListAsync();
        await Assert.ThrowsAsync<GigstackConnectionException>(() => client.Clients.DeleteAsync("c"));
        Assert.Equal(4, _server.Calls.Count);
    }

    [Fact]
    public async Task DoesNotWaitTooLong()
    {
        _server.Reply = (_, _) => new Reply { Status = 429, Headers = { ["Retry-After"] = "3600" } };
        await Assert.ThrowsAsync<RateLimitException>(() => Client().Clients.ListAsync());
        Answer(404, "{}");
        await Assert.ThrowsAsync<NotFoundException>(() => Client().Clients.ListAsync());
        Assert.Equal(2, _server.Calls.Count);
    }

    [Theory]
    [InlineData(400, "{\"error\":{\"code\":\"validation_failed\",\"message\":\"Request validation failed\",\"details\":[\"name: Missing required field\"]}}",
        typeof(ValidationException), "validation_failed", "400 Request validation failed (name: Missing required field)")]
    [InlineData(400, "{\"message\":\"Invalid body\",\"errors\":[{\"path\":\"invoice_type\",\"message\":\"Value not in enum\"}]}",
        typeof(ValidationException), null, "400 Invalid body (invoice_type: Value not in enum)")]
    [InlineData(401, "{\"message\":\"Jwt is missing\",\"code\":401}", typeof(AuthenticationException), null, "401 Jwt is missing")]
    [InlineData(403, "{\"message\":\"API Key inválida\"}", typeof(PermissionException), null, "403 API Key inválida")]
    [InlineData(409, "{\"error\":\"conflict\"}", typeof(ConflictException), "conflict", "409 conflict")]
    [InlineData(404, "{\"error\":{\"code\":\"resource_access_failed\",\"message\":\"Error accessing service\",\"details\":\"services data not found\"}}",
        typeof(NotFoundException), "resource_access_failed", "404 Error accessing service (services data not found)")]
    [InlineData(500, "{\"message\":\"Resource resolution failed\",\"error\":\"Internal error\"}", typeof(ServerException), null, "500 Resource resolution failed (Internal error)")]
    [InlineData(302, "", typeof(GigstackApiException), null, "302 The API tried to redirect the call; it was not followed to protect the key")]
    [InlineData(500, "null", typeof(ServerException), null, "500 The API answered with an error")]
    [InlineData(502, "<html>down</html>", typeof(ServerException), null, "502 The API answered with an error")]
    [InlineData(418, "", typeof(GigstackApiException), null, "418 The API answered with an error")]
    public async Task ErrorShapes(int status, string body, Type type, string? code, string message)
    {
        Answer(status, body);
        var error = await Assert.ThrowsAnyAsync<GigstackApiException>(() => Client().Clients.CreateAsync(new()));
        Assert.Equal((type, status, code, message, body), (error.GetType(), error.Status, error.Code, error.Message, error.Body));
    }

    [Fact]
    public async Task NoAnswer()
    {
        _server.Reply = (_, _) => new Reply { Hang = 600, Drop = true };
        var hurried = new GigstackClient(Options(retries: 0, timeout: 150));
        Assert.True((await Assert.ThrowsAsync<GigstackTimeoutException>(() => hurried.Invoices.CreateIncomeAsync(new()))).MayHaveCompleted);
        Assert.False((await Assert.ThrowsAsync<GigstackTimeoutException>(() => hurried.Clients.ListAsync())).MayHaveCompleted);
        Assert.Equal(2, _server.Calls.Count);
        using var cancel = new CancellationTokenSource(100);
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() => Client().Clients.ListAsync(cancellationToken: cancel.Token));
        _server.Calls.Clear();
        _server.Reply = (_, n) => new Reply { Drop = n == 1 };
        await Client().Clients.ListAsync();
    }

    /// <summary>Part of the answer arrives and the server stops sending.</summary>
    [Fact]
    public async Task AStalledAnswerTimesOut()
    {
        _server.Reply = (_, _) => new Reply { Stall = 8000 };
        var hurried = new GigstackClient(Options(retries: 0, timeout: 300));
        var watch = System.Diagnostics.Stopwatch.StartNew();
        Assert.True((await Assert.ThrowsAsync<GigstackTimeoutException>(() => hurried.Invoices.CreateIncomeAsync(new()))).MayHaveCompleted);
        Assert.False((await Assert.ThrowsAsync<GigstackTimeoutException>(() => hurried.Clients.ListAsync())).MayHaveCompleted);
        using var cancel = new CancellationTokenSource(300);
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() => Client().Clients.ListAsync(cancellationToken: cancel.Token));
        Assert.InRange(watch.ElapsedMilliseconds, 0, 6000);
    }

    [Fact]
    public async Task TheKeyDoesNotLeak()
    {
        _server.Reply = (_, _) => new Reply { Status = 302, Headers = { ["Location"] = _server.Url + "/other" } };
        var error = await Assert.ThrowsAsync<GigstackApiException>(() => Client().Clients.ListAsync());
        Assert.Single(_server.Calls);
        Assert.DoesNotContain(Key, error.ToString() + Client() + JsonSerializer.Serialize(Client()));
        Answer(200, "{\"data\":[]}");
        await Client().Clients.ListAsync(options: new() { Headers = new Dictionary<string, string> { ["authorization"] = "Bearer other", ["X-One"] = "1" } });
        Assert.Equal(("Bearer " + Key, "1"), (Last.Headers["Authorization"], Last.Headers["X-One"]));
    }

    [Fact]
    public async Task Configuration()
    {
        foreach (var url in new[] { "http://api.gigstack.io/v2", "ftp://localhost", "nothing", "https://a:b@x.mx", "https://x.mx?a=1", "http://localhost.other.mx" })
        {
            Assert.Throws<GigstackException>(() => new GigstackClient(new GigstackOptions { ApiKey = Key, BaseUrl = url }));
        }
        foreach (var key in new[] { "a b", "a\nb" }) Assert.Throws<GigstackException>(() => new GigstackClient(key));
        foreach (var key in new[] { "", " " })
        {
            Assert.Contains("GIGSTACK_API_KEY", (await Assert.ThrowsAsync<GigstackException>(() => new GigstackClient(new GigstackOptions { ApiKey = key, BaseUrl = _server.Url }).Clients.ListAsync())).Message);
        }
        Assert.DoesNotContain("secret", Assert.Throws<GigstackException>(() => new GigstackClient("key\u200bsecret")).Message);
        foreach (var timeout in new[] { TimeSpan.Zero, TimeSpan.FromSeconds(-1), TimeSpan.MaxValue })
        {
            await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.CreateAsync(new(), new() { Timeout = timeout }));
        }
        await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.CreateAsync(new() { ["x"] = double.NaN }));
        await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.ListAsync(new() { ["x"] = typeof(string) }));
        foreach (var id in new[] { "", " ", ".", "..", null })
        {
            Assert.Contains("identifier", (await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.RetrieveAsync(id!))).Message);
        }
        Assert.Empty(_server.Calls);
    }

    [Fact]
    public async Task Files()
    {
        await Client().Clients.UploadCsfAsync(new() { File = new FileUpload(Encoding.UTF8.GetBytes("%PDF"), "csf\"\r\nX: 1.pdf", "application/pdf") }, new() { ClientId = "c1" });
        Assert.StartsWith("multipart/form-data; boundary=", Last.Headers["Content-Type"]);
        Assert.Contains("name=\"file\"; filename=\"csf%22  X: 1.pdf\"; filename*=utf-8''csf%22%20%20X%3A%201.pdf\r\n", Last.Text);
        Assert.Contains("Content-Type: application/pdf\r\n", Last.Text);
        Assert.Contains("\r\n\r\n%PDF\r\n--", Last.Text);
        Assert.Equal("client_id=c1", Last.Query);
        _server.Reply = (_, _) => new Reply { Raw = new byte[] { 1, 255 }, Headers = { ["Content-Type"] = "text/html" } };
        var file = await Client().OAuth2.AuthorizeAsync(new());
        Assert.Equal("text/html", file.ContentType);
        Assert.Equal(new byte[] { 1, 255 }, file.Data);
        Answer(200, "{\"data\":{\"files\":[{\"content\":\"PGEvPg==\",\"type\":\"application/xml\"}]}}");
        file = await Client().Payroll.DownloadXmlAsync("r1");
        Assert.Equal(("type=xml", "r1.xml", "application/xml", 4), (Last.Query, file.FileName, file.ContentType, file.Data.Length));

        const string both = "{\"data\":[{\"filename\":\"a.xml\",\"type\":\"application/xml\",\"content\":\"PGEvPg==\"},{\"filename\":\"a.pdf\",\"type\":\"application/pdf\",\"content\":\"JVBERg==\"}]}";
        Answer(200, both);
        file = await Client().Invoices.DownloadPdfAsync("u1");
        Assert.Equal(("file_type=pdf", "a.pdf", "application/pdf", "%PDF"), (Last.Query, file.FileName, file.ContentType, Encoding.UTF8.GetString(file.Data)));
        Assert.Equal("<a/>", Encoding.UTF8.GetString((await Client().Retentions.DownloadXmlAsync("u1")).Data));
        Answer(200, "{\"data\":{\"package_id\":\"p\",\"content\":\"AQI=\",\"content_type\":\"application/zip\",\"encoding\":\"base64\"}}");
        file = await Client().SatBulkDownload.DownloadPackageZipAsync("p");
        Assert.Equal(("p.zip", "application/zip", 2), (file.FileName, file.ContentType, file.Data.Length));
        Answer(200, "{\"pdf\":\"JVBERg==\"}");
        Assert.Equal("u1.pdf", (await Client().SatBulkDownload.DownloadSatPdfAsync("u1")).FileName);
        foreach (var bad in new[] { "{\"data\":[]}", "{\"data\":{}}", "{\"data\":[{\"filename\":\"a.xml\",\"content\":\"PGEvPg==\"}]}", "{\"data\":{\"pdf\":\"%%\"}}" })
        {
            Answer(200, bad);
            await Assert.ThrowsAsync<GigstackException>(() => Client().Invoices.DownloadPdfAsync("u1"));
        }
    }

    [Fact]
    public async Task IdempotencyKey()
    {
        await Client().Payments.CreateRegisterBatchAsync(new(), options: new() { IdempotencyKey = "batch-0001" });
        Assert.Equal("batch-0001", Last.Headers["Idempotency-Key"]);
        Assert.Contains("idempotency_key", (await Assert.ThrowsAsync<GigstackException>(() => Client().Clients.CreateAsync(new(), options: new() { IdempotencyKey = "batch-0001" }))).Message);
        Assert.Single(_server.Calls);
    }

    [Fact]
    public async Task Forms()
    {
        var anonymous = new GigstackClient(new GigstackOptions { ApiKey = "", BaseUrl = _server.Url });
        await anonymous.OAuth2.TokenAsync(new() { GrantType = "authorization_code", Code = "a b&c", CodeVerifier = null });
        Assert.Equal(("application/x-www-form-urlencoded", "grant_type=authorization_code&code=a%20b%26c"), (Last.Headers["Content-Type"], Last.Text));
    }

    [Fact]
    public async Task RawRequest()
    {
        await Client().WithTeam("t").RequestAsync("get", "/pricing", new { country = "MX" });
        Assert.Equal(("GET", "/v2/pricing", "country=MX&team=t"), (Last.Method, Last.Path, Last.Query));
        await Client().RequestAsync("POST", "/clients", body: new { name = "Ana" });
        Assert.Equal("{\"name\":\"Ana\"}", Last.Text);
        foreach (var path in new[] { "pricing", "//other.com", "/a/../b", "/a?b=1", "/..", "/a b", "/%2E%2e/x" })
        {
            await Assert.ThrowsAsync<GigstackException>(() => Client().RequestAsync("GET", path));
        }
    }

    [Fact]
    public void Webhooks()
    {
        const string body = "{\"type\":\"payment.succeeded\",\"n\":\"ñ\"}", secret = "whsec_abc";
        var now = DateTimeOffset.UtcNow.ToUnixTimeSeconds();
        var good = Signed(body, secret, now);
        Assert.Equal("ñ", (string?)WebhookSignature.Verify(body, good, secret)["n"]);
        Invalid(() => WebhookSignature.Verify(body + " ", good, secret));
        Invalid(() => WebhookSignature.Verify(body, good, "whsec_other"));
        Invalid(() => WebhookSignature.Verify(body, good, ""));
        Invalid(() => WebhookSignature.Verify(body, _ => null, secret));
        Invalid(() => WebhookSignature.Verify(body, Signed(body, secret, now - 301), secret));
        Invalid(() => WebhookSignature.Verify(body, name => name == "Webhook-Timestamp" ? "²" : good(name), secret));
        Invalid(() => WebhookSignature.Verify("x", Signed("x", secret, now), secret));

        var hex = "sha256=" + string.Concat(Hmac(secret, body).Select(b => b.ToString("x2")));
        Assert.Equal("ñ", (string?)WebhookSignature.VerifyLegacy(Encoding.UTF8.GetBytes(body), name => name == "X-Gigstack-Signature" ? hex : null, secret)["n"]);
        Invalid(() => WebhookSignature.VerifyLegacy(Encoding.UTF8.GetBytes(body), _ => null, secret));
    }

    private static void Invalid(Action action) => Assert.Throws<WebhookSignatureException>(action);

    private static byte[] Hmac(string secret, string text)
    {
        using var hmac = new HMACSHA256(Encoding.UTF8.GetBytes(secret));
        return hmac.ComputeHash(Encoding.UTF8.GetBytes(text));
    }

    private static Func<string, string?> Signed(string body, string secret, long timestamp)
    {
        var headers = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase)
        {
            ["Webhook-Id"] = "msg_1",
            ["Webhook-Timestamp"] = timestamp.ToString(),
            ["Webhook-Signature"] = "v1,ñ v1," + Convert.ToBase64String(Hmac(secret, $"msg_1.{timestamp}.{body}")),
        };
        return name => headers.TryGetValue(name, out var value) ? value : null;
    }
}
