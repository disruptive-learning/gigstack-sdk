using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Net;
using System.Net.Sockets;
using System.Text;
using System.Threading;
using System.Threading.Tasks;

namespace Gigstack.Tests;

internal sealed class Seen
{
    public string Method = "", Path = "", Query = "";
    public Dictionary<string, string> Headers = new(StringComparer.OrdinalIgnoreCase);
    public byte[] Body = Array.Empty<byte>();
    public string Text => Encoding.UTF8.GetString(Body);
}

internal sealed class Reply
{
    public int Status = 200, Hang, Stall;
    public byte[]? Raw;
    public string Body = "{\"data\":[]}";
    public Dictionary<string, string> Headers = new() { ["Content-Type"] = "application/json" };
    public bool Drop;
}

/// <summary>Mock server: keeps every request and answers what the test says.</summary>
internal sealed class MockServer : IDisposable
{
    private readonly TcpListener _listener = new(IPAddress.Loopback, 0);
    public readonly List<Seen> Calls = new();
    public Func<Seen, int, Reply> Reply = (_, _) => new Reply();

    public MockServer()
    {
        _listener.Start();
        _ = Task.Run(async () =>
        {
            while (true)
            {
                var client = await _listener.AcceptTcpClientAsync();
                new Thread(() => Serve(client)) { IsBackground = true }.Start();
            }
        });
    }

    public string Url => $"http://127.0.0.1:{((IPEndPoint)_listener.LocalEndpoint).Port}/v2";

    public void Dispose() => _listener.Stop();

    private void Serve(TcpClient client)
    {
        try
        {
            using (client)
            {
                client.NoDelay = true;
                var stream = client.GetStream();
                while (Line(stream) is { } first)
                {
                    var call = new Seen();
                    var target = first.Split(' ')[1].Split(new[] { '?' }, 2);
                    (call.Method, call.Path, call.Query) = (first.Split(' ')[0], target[0], target.ElementAtOrDefault(1) ?? "");
                    while (Line(stream) is { Length: > 0 } header)
                    {
                        var pair = header.Split(new[] { ':' }, 2);
                        call.Headers[pair[0]] = call.Headers.TryGetValue(pair[0], out var other) ? other + " + " + pair[1].Trim() : pair[1].Trim();
                    }
                    if (call.Headers.TryGetValue("Expect", out _)) stream.Write(Encoding.ASCII.GetBytes("HTTP/1.1 100 Continue\r\n\r\n"), 0, 25);
                    call.Body = new byte[call.Headers.TryGetValue("Content-Length", out var length) ? int.Parse(length) : 0];
                    for (var read = 0; read < call.Body.Length;) read += stream.Read(call.Body, read, call.Body.Length - read);
                    int number;
                    lock (Calls)
                    {
                        Calls.Add(call);
                        number = Calls.Count;
                    }
                    var answer = Reply(call, number);
                    Thread.Sleep(answer.Hang);
                    if (answer.Drop) return;
                    var body = answer.Raw ?? Encoding.UTF8.GetBytes(answer.Body);
                    var head = $"HTTP/1.1 {answer.Status} X\r\nContent-Length: {body.Length}\r\n" + string.Concat(answer.Headers.Select(h => $"{h.Key}: {h.Value}\r\n")) + "\r\n";
                    var bytes = Encoding.UTF8.GetBytes(head).Concat(body).ToArray();
                    stream.Write(bytes, 0, answer.Stall > 0 ? bytes.Length - 3 : bytes.Length);
                    Thread.Sleep(answer.Stall);
                }
            }
        }
        catch (Exception error) when (error is IOException or SocketException or ObjectDisposedException)
        {
            // The test ended or the client closed the connection.
        }
    }

    private static string? Line(Stream stream)
    {
        var bytes = new List<byte>();
        for (var value = stream.ReadByte(); value != '\n'; value = stream.ReadByte())
        {
            if (value < 0) return null;
            if (value != '\r') bytes.Add((byte)value);
        }
        return Encoding.UTF8.GetString(bytes.ToArray());
    }
}
