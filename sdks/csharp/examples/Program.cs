// dotnet run --project examples -- quickstart
switch (args.FirstOrDefault())
{
    case "quickstart":
        await Quickstart.RunAsync();
        break;
    case "invoicing":
        await Invoicing.RunAsync();
        break;
    case "webhooks":
        await Webhooks.RunAsync();
        break;
    default:
        Console.WriteLine("Choose an example: quickstart, invoicing or webhooks.");
        break;
}
