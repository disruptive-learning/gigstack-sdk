<?php

declare(strict_types=1);

namespace Gigstack\Tests;

use Generator;
use Gigstack\Files\FileUpload;
use Gigstack\GigstackClient;
use Gigstack\Http\HttpRequest;
use Gigstack\Http\HttpResponse;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;
use Gigstack\Tests\Support\MockHttpClient;
use Gigstack\Version;
use PHPUnit\Framework\TestCase;

final class ParityTest extends TestCase
{
    /** @var array<string, mixed> */
    private static array $manifest;

    public static function setUpBeforeClass(): void
    {
        $specPath = dirname(__DIR__, 3) . '/spec/sdk-operations.json';
        self::assertFileExists($specPath, 'Canonical spec/sdk-operations.json must exist.');

        $raw = file_get_contents($specPath);
        self::assertIsString($raw);

        $decoded = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
        self::assertIsArray($decoded);

        /** @var array<string, mixed> $decoded */
        self::$manifest = $decoded;
    }

    public function testAll378OperationsParity(): void
    {
        /** @var list<array<string, mixed>> $resources */
        $resources = self::$manifest['resources'];
        /** @var list<array<string, mixed>> $operations */
        $operations = self::$manifest['operations'];

        self::assertCount(30, $resources, 'Expected 30 API v2 resources.');
        self::assertCount(378, $operations, 'Expected 378 canonical API v2 operations.');

        $mock = new MockHttpClient();
        $client = new GigstackClient(
            apiKey: 'test_api_key_parity_0123456789',
            baseUrl: 'https://api.gigstack.io/v2',
            maxRetries: 0,
            httpClient: $mock,
        );

        $keylessMock = new MockHttpClient();
        $keylessClient = new GigstackClient(
            apiKey: null,
            baseUrl: 'https://api.gigstack.io/v2',
            maxRetries: 0,
            httpClient: $keylessMock,
        );

        // Verify all 30 resource properties exist on GigstackClient
        foreach ($resources as $res) {
            $prop = (string) $res['resource_camel'];
            self::assertTrue(
                property_exists($client, $prop),
                sprintf('GigstackClient missing resource property $%s', $prop),
            );
        }

        $checked = 0;
        $publicChecked = 0;

        foreach ($operations as $op) {
            $opId = (string) $op['operationId'];
            $resCamel = (string) $op['resource_camel'];
            $methodCamel = (string) $op['method_camel'];
            $httpMethod = (string) $op['http_method'];
            $relativePath = (string) $op['relative_path'];
            /** @var list<string> $pathParams */
            $pathParams = $op['path_params'];
            /** @var list<string> $requiredQuery */
            $requiredQuery = $op['required_query_params'];
            $hasBody = (bool) $op['has_body'];
            $contentType = is_string($op['content_type']) ? $op['content_type'] : null;
            $auth = (string) $op['auth'];
            $envelopeStyle = (string) $op['envelope_style'];
            $unwrapMode = (string) $op['unwrap_mode'];

            $resourceObj = $client->{$resCamel};
            self::assertTrue(
                method_exists($resourceObj, $methodCamel),
                sprintf('Resource %s missing method %s() for operation %s', $resCamel, $methodCamel, $opId),
            );

            // Build synthetic arguments
            $args = [];
            $expectedPath = '/v2' . $relativePath;
            foreach ($pathParams as $pName) {
                $val = 'test_' . $pName;
                $args[] = $val;
                $expectedPath = str_replace('{' . $pName . '}', rawurlencode($val), $expectedPath);
            }

            $query = [];
            foreach ($requiredQuery as $qName) {
                $query[$qName] = 'val_' . $qName;
            }

            $options = null;
            if (!$hasBody) {
                $args[] = $query;
            } else {
                $payload = $this->buildSyntheticPayload($op);
                $args[] = $payload;
                if ($query !== []) {
                    $options = RequestOptions::withQuery($query);
                }
            }
            $args[] = $options;

            // Enqueue matching fixture response
            $fixtureBody = $this->buildFixtureResponse($envelopeStyle, $opId);
            $mock->reset();
            $mock->enqueue(new HttpResponse(200, ['Content-Type' => 'application/json'], $fixtureBody));

            $result = $resourceObj->{$methodCamel}(...$args);

            $captured = $mock->lastRequest();
            self::assertInstanceOf(HttpRequest::class, $captured, "No HTTP request captured for {$opId}");

            // 1. Assert HTTP method
            self::assertSame($httpMethod, $captured->method, "HTTP method mismatch for {$opId}");

            // 2. Assert exact interpolated path
            $parsedUrl = parse_url($captured->url);
            self::assertIsArray($parsedUrl);
            self::assertSame($expectedPath, $parsedUrl['path'] ?? null, "Path mismatch for {$opId}");

            // 3. Assert required query params were sent
            if ($query !== []) {
                parse_str($parsedUrl['query'] ?? '', $sentQuery);
                foreach ($query as $qKey => $qVal) {
                    self::assertSame($qVal, $sentQuery[$qKey] ?? null, "Missing query param {$qKey} for {$opId}");
                }
            }

            // 4. Assert Auth header
            if ($auth === 'bearer') {
                self::assertSame(
                    'Bearer test_api_key_parity_0123456789',
                    $captured->getHeader('Authorization'),
                    "Bearer auth missing for {$opId}",
                );
            } else {
                self::assertNull(
                    $captured->getHeader('Authorization'),
                    "Public/OAuth2 endpoint {$opId} should not send Authorization header",
                );
            }

            // 5. Assert Content-Type
            if ($contentType === 'multipart/form-data') {
                self::assertSame('multipart/form-data', $captured->getHeader('Content-Type'), "Multipart Content-Type mismatch for {$opId}");
                self::assertNotNull($captured->multipart, "Multipart payload missing for {$opId}");
            } elseif ($contentType === 'application/x-www-form-urlencoded') {
                self::assertSame('application/x-www-form-urlencoded', $captured->getHeader('Content-Type'), "Form Content-Type mismatch for {$opId}");
                self::assertNotNull($captured->body, "Form body missing for {$opId}");
            } elseif ($contentType === 'application/json') {
                self::assertSame('application/json', $captured->getHeader('Content-Type'), "JSON Content-Type mismatch for {$opId}");
                self::assertNotNull($captured->body, "JSON body missing for {$opId}");
            }

            // 6. Assert User-Agent & no X-Gigstack-Client
            self::assertSame(Version::USER_AGENT, $captured->getHeader('User-Agent'), "User-Agent mismatch for {$opId}");
            self::assertNull($captured->getHeader('X-Gigstack-Client'), "X-Gigstack-Client must not be set for {$opId}");

            // 7. Assert response unwrapping according to unwrap_mode
            if ($unwrapMode === 'page') {
                self::assertInstanceOf(Page::class, $result, "Paginated op {$opId} must return Page");
                self::assertCount(1, $result->data, "Page data count mismatch for {$opId}");
            } elseif ($unwrapMode === 'data') {
                self::assertIsArray($result, "Data op {$opId} should unwrap data");
                self::assertSame($opId, $result['op'] ?? null, "Unwrapped data mismatch for {$opId}");
            } else {
                self::assertIsArray($result, "Raw op {$opId} should return decoded JSON");
                self::assertSame($opId, $result['op'] ?? null, "Raw response mismatch for {$opId}");
            }

            // 8. Verify non-bearer endpoints succeed on a keyless client
            if ($auth !== 'bearer') {
                $keylessMock->reset();
                $keylessMock->enqueue(new HttpResponse(200, ['Content-Type' => 'application/json'], $fixtureBody));
                $keylessRes = $keylessClient->{$resCamel}->{$methodCamel}(...$args);
                self::assertNotNull($keylessRes, "Keyless call failed for public/oauth2 op {$opId}");
                $publicChecked++;
            }

            $checked++;
        }

        self::assertSame(378, $checked);
        self::assertSame(22, $publicChecked);
    }

    public function testAll40PaginatedAutoPagingMethods(): void
    {
        /** @var list<array<string, mixed>> $operations */
        $operations = self::$manifest['operations'];
        $paginatedOps = array_values(array_filter(
            $operations,
            static fn (array $op): bool => $op['pagination'] !== null,
        ));

        self::assertCount(40, $paginatedOps, 'Expected 40 paginated API v2 operations.');

        $mock = new MockHttpClient();
        $client = new GigstackClient(
            apiKey: 'test_api_key_paging_0123456789',
            baseUrl: 'https://api.gigstack.io/v2',
            maxRetries: 0,
            httpClient: $mock,
        );

        foreach ($paginatedOps as $op) {
            $opId = (string) $op['operationId'];
            $resCamel = (string) $op['resource_camel'];
            $autoMethod = (string) $op['method_camel'] . 'AutoPaging';
            /** @var list<string> $pathParams */
            $pathParams = $op['path_params'];
            /** @var array<string, mixed> $pagination */
            $pagination = $op['pagination'];
            $style = (string) $pagination['style'];
            $reqParam = (string) $pagination['request_param'];

            $resourceObj = $client->{$resCamel};
            self::assertTrue(
                method_exists($resourceObj, $autoMethod),
                sprintf('Resource %s missing auto-paging method %s() for %s', $resCamel, $autoMethod, $opId),
            );

            $args = [];
            foreach ($pathParams as $pName) {
                $args[] = 'test_' . $pName;
            }
            $args[] = ['limit' => 2];

            $mock->reset();
            $mock->enqueue(new HttpResponse(200, ['Content-Type' => 'application/json'], $this->buildPageFixture($style, 1)));
            $mock->enqueue(new HttpResponse(200, ['Content-Type' => 'application/json'], $this->buildPageFixture($style, 2)));

            $gen = $resourceObj->{$autoMethod}(...$args);
            self::assertInstanceOf(Generator::class, $gen, "{$autoMethod} must return a Generator");

            $items = iterator_to_array($gen, false);
            self::assertCount(3, $items, "AutoPaging item count mismatch for {$opId}");
            self::assertCount(2, $mock->requests, "Expected 2 page requests for {$opId}");

            // Verify second page request included the expected pagination query parameter
            $secondUrl = parse_url($mock->requests[1]->url);
            self::assertIsArray($secondUrl);
            parse_str($secondUrl['query'] ?? '', $secondQuery);
            self::assertArrayHasKey($reqParam, $secondQuery, "Second page missing '{$reqParam}' for {$opId}");
            self::assertSame('2', $secondQuery['limit'] ?? null, "Filter 'limit' lost on page 2 for {$opId}");
        }
    }

    public function testPathParamUrlEncoding(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":{"id":"ok"}}'),
        ]);
        $client = new GigstackClient(apiKey: 'test_key_encoding', maxRetries: 0, httpClient: $mock);
        $client->clients->retrieve('cli with+space');

        $req = $mock->lastRequest();
        self::assertNotNull($req);
        $parsed = parse_url($req->url);
        self::assertSame('/v2/clients/cli%20with%2Bspace', $parsed['path'] ?? null);
    }

    /**
     * @param array<string, mixed> $op
     * @return array<string, mixed>
     */
    private function buildSyntheticPayload(array $op): array
    {
        $contentType = is_string($op['content_type']) ? $op['content_type'] : null;
        /** @var list<string> $fields */
        $fields = $op['required_body_fields'] !== [] ? $op['required_body_fields'] : $op['body_fields'];

        if ($contentType === 'multipart/form-data') {
            $payload = [];
            foreach ($fields as $f) {
                if (in_array($f, ['file', 'cert', 'key', 'movements_file', 'commissions_file'], true)) {
                    $payload[$f] = new FileUpload($f . '.bin', 'sample-bytes', 'application/octet-stream');
                } else {
                    $payload[$f] = 'sample_' . $f;
                }
            }
            if ($payload === []) {
                $payload['file'] = new FileUpload('upload.bin', 'sample-bytes');
            }
            return $payload;
        }

        if ($contentType === 'application/x-www-form-urlencoded') {
            $payload = [];
            foreach ($fields as $f) {
                $payload[$f] = 'val_' . $f;
            }
            return $payload !== [] ? $payload : ['grant_type' => 'authorization_code'];
        }

        return ['sample' => true];
    }

    private function buildFixtureResponse(string $envelopeStyle, string $opId): string
    {
        return match ($envelopeStyle) {
            'standard' => json_encode(['success' => true, 'data' => ['op' => $opId]], JSON_THROW_ON_ERROR),
            'message_data' => json_encode(['message' => 'ok', 'data' => ['op' => $opId]], JSON_THROW_ON_ERROR),
            'list_next' => json_encode(['success' => true, 'data' => [['id' => '1', 'op' => $opId]], 'next' => null, 'has_more' => false, 'total_results' => 1], JSON_THROW_ON_ERROR),
            'list_cursor' => json_encode(['success' => true, 'data' => [['id' => '1', 'op' => $opId]], 'next_cursor' => null, 'has_more' => false], JSON_THROW_ON_ERROR),
            'list_page' => json_encode(['success' => true, 'data' => [['id' => '1', 'op' => $opId]], 'found' => 1, 'page' => 1, 'per_page' => 10], JSON_THROW_ON_ERROR),
            'list_starting_after' => json_encode(['success' => true, 'data' => [['id' => '1', 'op' => $opId]], 'next' => null, 'has_more' => false], JSON_THROW_ON_ERROR),
            'health' => json_encode(['status' => 'ok', 'module' => 'test', 'op' => $opId], JSON_THROW_ON_ERROR),
            default => json_encode(['op' => $opId, 'ok' => true], JSON_THROW_ON_ERROR),
        };
    }

    private function buildPageFixture(string $style, int $pageNum): string
    {
        if ($pageNum === 1) {
            return match ($style) {
                'cursor' => json_encode(['success' => true, 'data' => [['id' => 'a'], ['id' => 'b']], 'has_more' => true, 'next_cursor' => 'cur_2'], JSON_THROW_ON_ERROR),
                'page' => json_encode(['success' => true, 'data' => [['id' => 'a'], ['id' => 'b']], 'found' => 3, 'page' => 1, 'per_page' => 2], JSON_THROW_ON_ERROR),
                default => json_encode(['success' => true, 'data' => [['id' => 'a'], ['id' => 'b']], 'has_more' => true, 'next' => 'tok_2'], JSON_THROW_ON_ERROR),
            };
        }

        return match ($style) {
            'cursor' => json_encode(['success' => true, 'data' => [['id' => 'c']], 'has_more' => false, 'next_cursor' => null], JSON_THROW_ON_ERROR),
            'page' => json_encode(['success' => true, 'data' => [['id' => 'c']], 'found' => 3, 'page' => 2, 'per_page' => 2], JSON_THROW_ON_ERROR),
            default => json_encode(['success' => true, 'data' => [['id' => 'c']], 'has_more' => false, 'next' => null], JSON_THROW_ON_ERROR),
        };
    }
}
