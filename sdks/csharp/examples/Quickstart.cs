using Gigstack;

/// <summary>Lists your clients. It does not change anything.</summary>
internal static class Quickstart
{
    internal static async Task RunAsync()
    {
        var gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY
        Console.WriteLine($"API: {(await gigstack.Auth.HealthAsync()).ToJsonString()}");
        try
        {
            var page = await gigstack.Clients.ListAsync(new() { Limit = 5 });
            Console.WriteLine($"First page: {page.Data.Count} clients. More: {page.HasMore}");
            var total = 0;
            await foreach (var client in gigstack.Clients.ListAutoPagingAsync()) total++;
            Console.WriteLine($"All the pages: {total} clients");
        }
        catch (GigstackException error)
        {
            Console.WriteLine(error.Message);
        }
    }
}
