using System.Net;
using Gigstack;

/// <summary>Receives webhooks at http://localhost:8080/ and verifies their signature.</summary>
internal static class Webhooks
{
    internal static async Task RunAsync()
    {
        var secret = Environment.GetEnvironmentVariable("GIGSTACK_WEBHOOK_SECRET") ?? "";
        using var server = new HttpListener { Prefixes = { "http://localhost:8080/" } };
        server.Start();
        Console.WriteLine("Waiting for webhooks at http://localhost:8080/");
        while (true)
        {
            var call = await server.GetContextAsync();
            using var body = new MemoryStream();
            await call.Request.InputStream.CopyToAsync(body);
            try
            {
                var received = WebhookSignature.Verify(body.ToArray(), name => call.Request.Headers[name], secret);
                Console.WriteLine($"Event: {received["type"]}");
                call.Response.StatusCode = 200;
            }
            catch (WebhookSignatureException error)
            {
                Console.WriteLine(error.Message);
                call.Response.StatusCode = 400;
            }
            call.Response.Close();
        }
    }
}
