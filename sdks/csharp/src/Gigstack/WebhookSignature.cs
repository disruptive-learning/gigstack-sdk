using System;
using System.Globalization;
using System.Linq;
using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using System.Text.Json.Nodes;

namespace Gigstack;

/// <summary>Verification of webhook signatures.</summary>
public static class WebhookSignature
{
    /// <summary>Verifies the <c>Webhook-Signature</c> header and returns the event.</summary>
    /// <param name="rawBody">Body exactly as it arrived, before parsing it.</param>
    /// <param name="header">Function that returns a header, for example <c>name => Request.Headers[name]</c>.</param>
    /// <param name="secret">The complete signing secret, with its <c>whsec_</c> prefix.</param>
    /// <param name="tolerance">Maximum age. 5 minutes by default.</param>
    public static JsonNode Verify(byte[] rawBody, Func<string, string?> header, string secret, TimeSpan? tolerance = null) =>
        Verify(rawBody, header, secret, tolerance, DateTimeOffset.UtcNow);

    /// <inheritdoc cref="Verify(byte[], Func{string, string}, string, TimeSpan?)"/>
    public static JsonNode Verify(string rawBody, Func<string, string?> header, string secret, TimeSpan? tolerance = null) =>
        Verify(Encoding.UTF8.GetBytes(rawBody), header, secret, tolerance);

    internal static JsonNode Verify(byte[] rawBody, Func<string, string?> header, string secret, TimeSpan? tolerance, DateTimeOffset now)
    {
        CheckSecret(secret);
        var (id, timestamp, signature) = (header("Webhook-Id"), header("Webhook-Timestamp"), header("Webhook-Signature"));
        if (string.IsNullOrEmpty(id) || string.IsNullOrEmpty(timestamp) || string.IsNullOrEmpty(signature))
        {
            throw new WebhookSignatureException("The request does not have the signature headers.");
        }
        var limit = (tolerance ?? TimeSpan.FromMinutes(5)).TotalSeconds;
        if (!long.TryParse(timestamp, NumberStyles.None, CultureInfo.InvariantCulture, out var sent) || Math.Abs((double)now.ToUnixTimeSeconds() - sent) > limit)
        {
            throw new WebhookSignatureException("The webhook signature is outside the allowed time.");
        }
        var expected = Convert.ToBase64String(Hash(secret, Encoding.UTF8.GetBytes($"{id}.{timestamp}.").Concat(rawBody).ToArray()));
        if (!signature!.Split(' ').Any(part => part.StartsWith("v1,", StringComparison.Ordinal) && Same(part.Substring(3), expected)))
        {
            throw new WebhookSignatureException("The webhook signature does not match.");
        }
        return Parse(rawBody);
    }

    /// <summary>
    /// Verifies the previous signature, <c>X-Gigstack-Signature</c>. Only old webhooks that keep their <c>secret</c>
    /// use it, for SAT and batch events.
    /// </summary>
    public static JsonNode VerifyLegacy(byte[] rawBody, Func<string, string?> header, string secret)
    {
        CheckSecret(secret);
        var expected = "sha256=" + string.Concat(Hash(secret, rawBody).Select(b => b.ToString("x2", CultureInfo.InvariantCulture)));
        if (!Same((header("X-Gigstack-Signature") ?? "").Trim().ToLowerInvariant(), expected)) throw new WebhookSignatureException("The webhook signature does not match.");
        return Parse(rawBody);
    }

    private static void CheckSecret(string secret)
    {
        if (string.IsNullOrEmpty(secret)) throw new WebhookSignatureException("The signing secret of the webhook is missing.");
    }

    private static byte[] Hash(string secret, byte[] data)
    {
        using var hmac = new HMACSHA256(Encoding.UTF8.GetBytes(secret));
        return hmac.ComputeHash(data);
    }

    /// <summary>Compares in constant time, so that it gives no clues about the right signature.</summary>
    private static bool Same(string received, string expected)
    {
        var (a, b) = (Encoding.UTF8.GetBytes(received), Encoding.UTF8.GetBytes(expected));
        var difference = a.Length ^ b.Length;
        for (var i = 0; i < a.Length && i < b.Length; i++) difference |= a[i] ^ b[i];
        return difference == 0;
    }

    private static JsonNode Parse(byte[] rawBody)
    {
        try
        {
            return JsonNode.Parse(rawBody) ?? throw new WebhookSignatureException("The body of the webhook is empty.");
        }
        catch (JsonException error)
        {
            throw new WebhookSignatureException("The body of the webhook is not valid JSON.", error);
        }
    }
}
