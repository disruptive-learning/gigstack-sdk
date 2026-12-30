<?php

declare(strict_types=1);

namespace Gigstack\Tests;

use Gigstack\Config;
use Gigstack\Exception\ApiException;
use Gigstack\Exception\AuthenticationException;
use Gigstack\Exception\ConnectionException;
use Gigstack\Exception\RateLimitException;
use Gigstack\Exception\ValidationException;
use Gigstack\GigstackClient;
use Gigstack\Http\HttpResponse;
use Gigstack\Http\Transport;
use Gigstack\RequestOptions;
use Gigstack\Tests\Support\MockHttpClient;
use PHPUnit\Framework\TestCase;

final class TransportTest extends TestCase
{
    /** @var array<string, mixed> */
    private static array $vectors;

    public static function setUpBeforeClass(): void
    {
        $path = dirname(__DIR__, 3) . '/spec/test-vectors.json';
        $raw = file_get_contents($path);
        self::assertIsString($raw);
        $decoded = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        self::assertIsArray($decoded);
        /** @var array<string, mixed> $decoded */
        self::$vectors = $decoded;
    }

    public function testBaseUrlValidationFromTestVectors(): void
    {
        /** @var array<string, list<string>> $sec */
        $sec = self::$vectors['security'];

        foreach ($sec['valid_base_urls'] as $valid) {
            $config = new Config(apiKey: 'k', baseUrl: $valid);
            self::assertSame(rtrim($valid, '/'), $config->baseUrl);
        }

        foreach ($sec['invalid_base_urls'] as $invalid) {
            try {
                new Config(apiKey: 'k', baseUrl: $invalid);
                self::fail(sprintf('Expected ValidationException for invalid baseUrl: %s', $invalid));
            } catch (ValidationException $e) {
                self::assertNotSame('', $e->getMessage());
            }
        }
    }

    public function testPathParamTraversalGuardFromTestVectors(): void
    {
        /** @var array<string, list<string>> $sec */
        $sec = self::$vectors['security'];

        $mock = new MockHttpClient();
        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        foreach ($sec['invalid_path_params'] as $badParam) {
            try {
                $client->clients->retrieve($badParam);
                self::fail(sprintf('Expected ValidationException for invalid path param: %s', json_encode($badParam)));
            } catch (ValidationException) {
                self::assertCount(0, $mock->requests, 'Invalid path param must fail before HTTP call');
            }
        }
    }

    public function testIdempotencyKeyValidationFromTestVectors(): void
    {
        /** @var array<string, list<string>> $sec */
        $sec = self::$vectors['security'];

        foreach ($sec['valid_idempotency_keys'] as $validKey) {
            $opts = new RequestOptions(idempotencyKey: $validKey);
            self::assertSame($validKey, $opts->idempotencyKey);
        }

        foreach ($sec['invalid_idempotency_keys'] as $invalidKey) {
            try {
                new RequestOptions(idempotencyKey: $invalidKey);
                self::fail(sprintf('Expected ValidationException for invalid idempotency key: %s', $invalidKey));
            } catch (ValidationException $e) {
                self::assertNotSame('', $e->getMessage());
            }
        }
    }

    public function testMissingApiKeyThrowsClientSideOnBearerEndpoint(): void
    {
        $mock = new MockHttpClient();
        $client = new GigstackClient(apiKey: null, maxRetries: 0, httpClient: $mock);

        try {
            $client->clients->list();
            self::fail('Expected AuthenticationException when calling bearer endpoint without key');
        } catch (AuthenticationException $e) {
            self::assertStringContainsString('API key', $e->getMessage());
            self::assertCount(0, $mock->requests);
        }
    }

    public function testPublicAndOAuth2EndpointsWorkWithoutApiKey(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"status":"ok","module":"auth"}'),
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"access_token":"tok_1","expires_in":3600}'),
        ]);
        $client = new GigstackClient(apiKey: null, maxRetries: 0, httpClient: $mock);

        $health = $client->auth->health();
        self::assertSame(['status' => 'ok', 'module' => 'auth'], $health);
        self::assertNull($mock->requests[0]->getHeader('Authorization'));

        $token = $client->oauth2->token(['grant_type' => 'authorization_code', 'code' => 'abc']);
        self::assertSame('tok_1', is_array($token) ? $token['access_token'] : null);
        self::assertNull($mock->requests[1]->getHeader('Authorization'));
    }

    public function testRedirectsBlockedAndNeverRetried(): void
    {
        $sleeps = [];
        $mock = new MockHttpClient([
            new HttpResponse(302, ['Location' => 'https://evil.example/steal'], ''),
        ]);
        $client = new GigstackClient(
            apiKey: 'secret_key_never_leak',
            maxRetries: 2,
            httpClient: $mock,
            sleeper: static function (int $ms) use (&$sleeps): void {
                $sleeps[] = $ms;
            },
        );

        try {
            $client->clients->list();
            self::fail('Expected ConnectionException on 302 redirect');
        } catch (ConnectionException $e) {
            self::assertTrue($e->isRedirectBlocked());
            self::assertSame(302, $e->statusCode);
            self::assertCount(1, $mock->requests);
            self::assertSame([], $sleeps);
        }
    }

    public function testConnectTeamOverrideAndConflictDetection(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":[]}'),
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":[]}'),
        ]);
        $client = new GigstackClient(
            apiKey: 'test_key',
            team: 'team_default',
            maxRetries: 0,
            httpClient: $mock,
        );

        // Default team injected
        $client->clients->list();
        self::assertStringContainsString('team=team_default', $mock->requests[0]->url);

        // RequestOptions overrides client default team
        $client->clients->list([], RequestOptions::withTeam('team_override'));
        self::assertStringContainsString('team=team_override', $mock->requests[1]->url);

        // Conflicting team in query throws ValidationException before HTTP call
        try {
            $client->clients->list(['team' => 'team_other']);
            self::fail('Expected ValidationException on query team conflict');
        } catch (ValidationException) {
            self::assertCount(2, $mock->requests);
        }

        // Conflicting team in body throws ValidationException before HTTP call
        try {
            $client->clients->create(['name' => 'Acme', 'team' => 'team_other']);
            self::fail('Expected ValidationException on body team conflict');
        } catch (ValidationException) {
            self::assertCount(2, $mock->requests);
        }
    }

    public function testSafeRetriesOnReadWithInjectedSleeper(): void
    {
        $sleeps = [];
        $mock = new MockHttpClient([
            new HttpResponse(503, [], '{"success":false,"error":{"code":"service_unavailable","message":"try again"}}'),
            new HttpResponse(429, ['Retry-After' => '2'], '{"success":false,"error":{"code":"rate_limit_exceeded","message":"slow down"}}'),
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":{"id":"cli_1"}}'),
        ]);

        $client = new GigstackClient(
            apiKey: 'test_key',
            maxRetries: 2,
            httpClient: $mock,
            sleeper: static function (int $ms) use (&$sleeps): void {
                $sleeps[] = $ms;
            },
            jitterProvider: static fn (): int => 100,
        );

        $result = $client->clients->retrieve('cli_1');
        self::assertSame(['id' => 'cli_1'], $result);
        self::assertCount(3, $mock->requests);
        // Attempt 1 backoff: 500 * 2^0 + 100 = 600ms; Attempt 2 Retry-After: 2000ms
        self::assertSame([600, 2000], $sleeps);
    }

    public function testReadRetriesConnectionError(): void
    {
        $sleeps = [];
        $mock = new MockHttpClient([
            new ConnectionException('transient socket reset', false),
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":{"id":"cli_2"}}'),
        ]);

        $client = new GigstackClient(
            apiKey: 'test_key',
            maxRetries: 2,
            httpClient: $mock,
            sleeper: static function (int $ms) use (&$sleeps): void {
                $sleeps[] = $ms;
            },
            jitterProvider: static fn (): int => 50,
        );

        $result = $client->clients->retrieve('cli_2');
        self::assertSame(['id' => 'cli_2'], $result);
        self::assertCount(2, $mock->requests);
        self::assertSame([550], $sleeps);
    }

    public function testNonTransientQuota429IsNotRetried(): void
    {
        foreach (['credit_limit', 'test_stamp_limit', 'daily_limit_exceeded'] as $quotaCode) {
            $sleeps = [];
            $mock = new MockHttpClient([
                new HttpResponse(429, [], json_encode(['success' => false, 'error' => ['code' => $quotaCode, 'message' => 'Quota reached']], JSON_THROW_ON_ERROR)),
            ]);

            $client = new GigstackClient(
                apiKey: 'test_key',
                maxRetries: 3,
                httpClient: $mock,
                sleeper: static function (int $ms) use (&$sleeps): void {
                    $sleeps[] = $ms;
                },
            );

            try {
                $client->clients->retrieve('cli_1');
                self::fail("Expected RateLimitException for {$quotaCode}");
            } catch (RateLimitException $e) {
                self::assertSame($quotaCode, $e->errorCode);
                self::assertFalse($e->isRetryable());
                self::assertCount(1, $mock->requests, "Quota 429 {$quotaCode} must not be retried");
                self::assertSame([], $sleeps);
            }
        }
    }

    public function testWritesAreNeverRetriedByDefaultAndOnlyWithOptInAndIdempotencyKey(): void
    {
        $sleeps = [];
        $mock = new MockHttpClient([
            new HttpResponse(503, [], '{"success":false,"error":{"code":"service_unavailable","message":"busy"}}'),
        ]);
        $client = new GigstackClient(
            apiKey: 'test_key',
            maxRetries: 2,
            httpClient: $mock,
            sleeper: static function (int $ms) use (&$sleeps): void {
                $sleeps[] = $ms;
            },
            jitterProvider: static fn (): int => 0,
        );

        // 1. Default: POST is NOT retried even with idempotency key
        try {
            $client->invoices->createIncome(['client' => 'cli_1'], new RequestOptions(idempotencyKey: 'idem_0123456789'));
            self::fail('Expected ApiException on 503');
        } catch (ApiException) {
            self::assertCount(1, $mock->requests);
            self::assertSame([], $sleeps);
        }

        // 2. retryWrites=true WITHOUT idempotencyKey: still NOT retried
        $mock->reset();
        $mock->enqueue(new HttpResponse(503, [], '{"success":false,"error":{"code":"service_unavailable","message":"busy"}}'));
        try {
            $client->invoices->createIncome(['client' => 'cli_1'], new RequestOptions(retryWrites: true));
            self::fail('Expected ApiException on 503 without idempotency key');
        } catch (ApiException) {
            self::assertCount(1, $mock->requests);
        }

        // 3. retryWrites=true WITH idempotencyKey: retried on 503
        $mock->reset();
        $mock->enqueue(new HttpResponse(503, [], '{"success":false,"error":{"code":"service_unavailable","message":"busy"}}'));
        $mock->enqueue(new HttpResponse(200, ['Content-Type' => 'application/json'], '{"message":"stamped","data":{"id":"inv_1"}}'));

        $res = $client->invoices->createIncome(
            ['client' => 'cli_1'],
            RequestOptions::withIdempotencyKey('idem_0123456789', retryWrites: true),
        );
        self::assertSame(['id' => 'inv_1'], $res);
        self::assertCount(2, $mock->requests);
        self::assertSame('idem_0123456789', $mock->requests[0]->getHeader('Idempotency-Key'));
        self::assertSame([500], $sleeps);
    }

    public function testHttp200SuccessFalseThrowsApiException(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":false,"error":{"code":"operation_unconfirmed","message":"Not confirmed"},"data":{"id":"stale"}}'),
        ]);
        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        try {
            $client->clients->retrieve('cli_1');
            self::fail('Expected ApiException for HTTP 200 success=false');
        } catch (ApiException $e) {
            self::assertSame(200, $e->statusCode);
            self::assertSame('operation_unconfirmed', $e->errorCode);
        }
    }

    public function testEmpty204AndRawRequest(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(204, [], ''),
            new HttpResponse(200, ['X-Request-Id' => 'req_123', 'Content-Type' => 'application/json'], '{"success":true,"data":{"id":"wh_1"},"operation":{"id":"op_1"}}'),
        ]);
        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        self::assertNull($client->clients->delete('cli_1'));

        $raw = $client->rawRequest('POST', '/webhooks', [], ['url' => 'https://example.com/hook'], null, Transport::AUTH_BEARER, 'application/json');
        self::assertSame(200, $raw->statusCode);
        self::assertSame('req_123', $raw->getHeader('x-request-id'));
        self::assertStringContainsString('"operation"', $raw->body);
    }

    public function testApiKeyNeverLeakedInDebugInfo(): void
    {
        $secret = 'gs_live_super_secret_token_9999999';
        $client = new GigstackClient(apiKey: $secret, httpClient: new MockHttpClient());

        $clientDump = print_r($client, true);
        $configDump = print_r($client->config, true);

        self::assertStringNotContainsString($secret, $clientDump);
        self::assertStringNotContainsString($secret, $configDump);
        self::assertStringContainsString('[REDACTED]', $configDump);
    }

    public function testEnvFallbacks(): void
    {
        $prevKey = getenv('GIGSTACK_API_KEY');
        $prevUrl = getenv('GIGSTACK_BASE_URL');
        $prevTeam = getenv('GIGSTACK_TEAM');

        try {
            putenv('GIGSTACK_API_KEY=env_api_key_123');
            putenv('GIGSTACK_BASE_URL=http://127.0.0.1:8080/v2');
            putenv('GIGSTACK_TEAM=team_from_env');

            $config = new Config();
            self::assertSame('env_api_key_123', $config->apiKey);
            self::assertSame('http://127.0.0.1:8080/v2', $config->baseUrl);
            self::assertSame('team_from_env', $config->team);
        } finally {
            putenv($prevKey === false ? 'GIGSTACK_API_KEY' : 'GIGSTACK_API_KEY=' . $prevKey);
            putenv($prevUrl === false ? 'GIGSTACK_BASE_URL' : 'GIGSTACK_BASE_URL=' . $prevUrl);
            putenv($prevTeam === false ? 'GIGSTACK_TEAM' : 'GIGSTACK_TEAM=' . $prevTeam);
        }
    }

    public function testStripsXGigstackClientAndBlocksGetHeadBodies(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":[]}'),
            new HttpResponse(200, ['Content-Type' => 'application/json'], ''),
        ]);

        $client = new GigstackClient(
            apiKey: 'test_key',
            maxRetries: 0,
            defaultHeaders: [
                'X-Gigstack-Client' => 'mcp',
                'Content-Type' => 'application/json',
                'X-Custom-Header' => 'keep-me',
            ],
            httpClient: $mock,
        );

        $opts = new RequestOptions(headers: ['x-gigstack-client' => 'mcp']);

        $client->rawRequest('GET', '/teams/tm_1/series', [], ['ignored' => true], $opts, Transport::AUTH_BEARER, 'application/json');
        $client->rawRequest('HEAD', '/clients', [], ['ignored' => true], $opts, Transport::AUTH_BEARER, 'application/json');

        self::assertCount(2, $mock->requests);
        foreach ($mock->requests as $req) {
            self::assertNull($req->getHeader('X-Gigstack-Client'));
            self::assertNull($req->getHeader('Content-Type'));
            self::assertSame('keep-me', $req->getHeader('X-Custom-Header'));
            self::assertNull($req->body);
            self::assertNull($req->multipart);
        }
    }
}
