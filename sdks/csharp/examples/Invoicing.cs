using Gigstack;

/// <summary>Stamps an invoice, downloads its files and cancels it. Use a test key.</summary>
internal static class Invoicing
{
    internal static async Task RunAsync()
    {
        var gigstack = new GigstackClient(); // reads GIGSTACK_API_KEY
        var client = await gigstack.Clients.CreateAsync(new()
        {
            Name = "Escuela Kemper Urgate", LegalName = "ESCUELA KEMPER URGATE", TaxId = "EKU9003173C9", TaxSystem = "601", Use = "G03",
            Address = new() { Country = "MEX", Zip = "42501" },
        });
        try
        {
            var invoice = await gigstack.Invoices.CreateIncomeAsync(new()
            {
                Client = new() { Id = (string?)client["id"] }, Currency = "MXN", Use = "G03", PaymentForm = "03", PaymentMethod = "PUE",
                Items =
                [
                    new()
                    {
                        Description = "One hour of consulting", ProductKey = "80101500", UnitKey = "E48", Quantity = 1, UnitPrice = 1000,
                        Taxes = [new() { Type = "IVA", Rate = 0.16m, Factor = "Tasa", Withholding = false, Inclusive = false }],
                    },
                ],
                // In your application, use your order number.
                IdempotencyKey = "example-" + Guid.NewGuid(),
            });
            if (invoice["livemode"]?.GetValue<bool>() == true) throw new InvalidOperationException("This example stamped a real invoice: use a test key.");
            var uuid = (string)invoice["uuid"]!;
            foreach (var file in new[] { await gigstack.Invoices.DownloadPdfAsync(uuid), await gigstack.Invoices.DownloadXmlAsync(uuid) })
            {
                Console.WriteLine($"{file.FileName}: {file.Data.Length} bytes");
            }
            var cancelled = await gigstack.Invoices.CancelAsync(uuid, new() { Motive = "02" });
            Console.WriteLine($"{uuid}: {cancelled["cancellation_status"]}");
        }
        catch (GigstackException error) when (error.MayHaveCompleted)
        {
            Console.WriteLine($"{error.Message} Look for the invoice before you repeat the call.");
        }
        catch (GigstackApiException error)
        {
            Console.WriteLine($"{error.Message} {error.Code} {error.Details}");
        }
        finally
        {
            await gigstack.Clients.DeleteAsync((string)client["id"]!);
        }
    }
}
