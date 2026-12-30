using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text.Json.Nodes;
using System.Text.RegularExpressions;
using System.Threading;
using System.Threading.Tasks;
using Xunit;

namespace Gigstack.Tests;

/// <summary>Calls every operation of <c>spec/sdk-operations.json</c> against a mock server.</summary>
public sealed class ParityTests : IDisposable
{
    private const string Key = "test_bearer_token_123";
    private readonly MockServer _server = new();

    public void Dispose() => _server.Dispose();

    internal static JsonNode Spec(string name)
    {
        var folder = new DirectoryInfo(AppContext.BaseDirectory);
        while (!File.Exists(Path.Combine(folder!.FullName, "spec", name))) folder = folder.Parent;
        return JsonNode.Parse(File.ReadAllText(Path.Combine(folder.FullName, "spec", name)))!;
    }

    [Fact]
    public async Task EveryOperation()
    {
        var spec = Spec("sdk-operations.json");
        var operations = spec["operations"]!.AsArray();
        // Public operations must work without a key.
        var withKey = new GigstackClient(new GigstackOptions { ApiKey = Key, BaseUrl = _server.Url, MaxRetries = 0 });
        var withoutKey = new GigstackClient(new GigstackOptions { ApiKey = "", BaseUrl = _server.Url, MaxRetries = 0 });
        foreach (var operation in operations)
        {
            var id = (string)operation!["operationId"]!;
            try
            {
                await Check(operation, (string)operation["auth"]! == "bearer" ? withKey : withoutKey);
            }
            catch (Exception error)
            {
                throw new InvalidOperationException(id, error);
            }
        }
        Assert.Equal(378, _server.Calls.Count - operations.Count(IsList));
        Assert.Equal(30, typeof(GigstackClient).GetProperties().Length);
        Assert.Equal((int)spec["counts"]!["resources"]!, typeof(GigstackClient).GetProperties().Length);
    }

    /// <summary>The manifest lists <c>getAirtableOperation</c> as paginated, but it returns the status of an operation.</summary>
    private static bool IsList(JsonNode? operation) => operation!["pagination"] is not null && (string)operation["operationId"]! != "getAirtableOperation";

    private async Task Check(JsonNode operation, GigstackClient client)
    {
        var name = (string)operation["resource_pascal"]!;
        var resource = typeof(GigstackClient).GetProperty(name == "APIKeys" ? "ApiKeys" : name)!.GetValue(client)!;
        var method = resource.GetType().GetMethod((string)operation["method_pascal"]! + "Async")!;
        Assert.Equal((bool)operation["deprecated"]!, method.GetCustomAttribute<ObsoleteAttribute>() is not null);
        var list = IsList(operation);
        var style = list ? (string)operation["pagination"]!["style"]! : "";
        var html = Names("response_content_types").SequenceEqual(new[] { "text/html" });
        _server.Reply = (call, _) => new Reply { Body = Answer(style, second: call.Query.Contains("tok_2") || call.Query.Contains("page=2")) };

        var result = await Invoke(method, resource);
        var seen = _server.Calls[_server.Calls.Count - 1];
        Assert.Equal((string)operation["http_method"]!, seen.Method);
        Assert.Equal("/v2" + Regex.Replace((string)operation["relative_path"]!, @"{(\w+)}", "test_$1"), seen.Path);
        foreach (var filter in Names("required_query_params")) Assert.Contains(filter + "=", seen.Query);
        Assert.Equal((string)operation["auth"]! == "bearer" ? "Bearer " + Key : null, seen.Headers.TryGetValue("Authorization", out var sent) ? sent : null);
        Assert.Equal("gigstack-sdk-csharp/0.1.0", seen.Headers["User-Agent"]);
        Assert.Equal(Names("required_header_params").Any(), seen.Headers.ContainsKey("Idempotency-Key"));
        var type = seen.Headers.TryGetValue("Content-Type", out var kind) ? kind.Split(';')[0] : null;
        Assert.True(type == (string?)operation["content_type"], $"{type} {operation["content_type"]}");
        foreach (var field in Names("required_body_fields")) Assert.Contains(field, seen.Text);

        if (html) Assert.IsType<BinaryFile>(result);
        else if (list) Assert.Equal(("1", true), ((string?)Assert.IsType<Page>(result).Data.Single()["id"], ((Page)result).HasMore));
        else if ((string)operation["unwrap_mode"]! == "raw") Assert.NotNull(Assert.IsType<JsonObject>(result)["data"]!["id"]);
        else Assert.Equal("res", (string?)Assert.IsType<JsonObject>(result)["id"]);

        if (list)
        {
            var ids = new List<string?>();
            var all = resource.GetType().GetMethod((string)operation["method_pascal"]! + "AutoPagingAsync")!;
            await foreach (var item in (IAsyncEnumerable<JsonNode>)all.Invoke(resource, Arguments(all))!) ids.Add((string?)item["id"]);
            Assert.Equal(new[] { "1", "2" }, ids);
            Assert.StartsWith((string)operation["pagination"]!["request_param"]! + "=", _server.Calls[_server.Calls.Count - 1].Query.Split('&').Last());
            _server.Calls.RemoveAt(_server.Calls.Count - 1);
        }

        IEnumerable<string> Names(string key) => operation[key]!.AsArray().Select(n => (string)n!);

        object?[] Arguments(MethodInfo target)
        {
            var ids = new Queue<string>(Names("path_params").Select(p => "test_" + p));
            return target.GetParameters().Select(p =>
            {
                if (p.ParameterType == typeof(string)) return ids.Dequeue();
                if (p.ParameterType == typeof(CancellationToken)) return CancellationToken.None;
                if (p.ParameterType == typeof(RequestOptions)) return RequestOptions();
                var input = (Input)Activator.CreateInstance(p.ParameterType)!;
                var fields = p.Name == "query" ? Names("required_query_params") : Names("required_body_fields");
                foreach (var field in fields)
                {
                    var file = p.ParameterType.GetProperties().Any(x => x.PropertyType == typeof(FileUpload) && x.Name == Pascal(field));
                    input[field] = file ? new FileUpload(new byte[] { 1, 2 }, "sample.bin") : "val_" + field;
                }
                return (object?)input;
            }).ToArray();
        }

        RequestOptions RequestOptions()
        {
            var options = new RequestOptions();
            if (Names("required_header_params").Any()) options.IdempotencyKey = "idem_parity_0123456789";
            if (Names("required_query_params").Contains("team")) options.Team = "team_parity";
            return options;
        }

        async Task<object> Invoke(MethodInfo target, object instance)
        {
            var task = (Task)target.Invoke(instance, Arguments(target))!;
            await task;
            return task.GetType().GetProperty("Result")!.GetValue(task)!;
        }
    }

    private static string Pascal(string name) => string.Concat(name.Split('_').Select(p => char.ToUpperInvariant(p[0]) + p.Substring(1)));

    private static string Answer(string style, bool second)
    {
        var data = "\"data\":[{\"id\":\"" + (second ? 2 : 1) + "\"}]";
        return style switch
        {
            "" => "{\"success\":true,\"data\":{\"id\":\"res\"}}",
            "page" => "{" + data + ",\"found\":2,\"per_page\":1,\"page\":" + (second ? 2 : 1) + "}",
            _ => "{" + data + ",\"has_more\":" + (second ? "false" : "true") + ",\"" + (style == "cursor" ? "next_cursor" : "next") + "\":" + (second ? "null" : "\"tok_2\"") + "}",
        };
    }
}
