<?php

declare(strict_types=1);

namespace Gigstack\Tests;

use Gigstack\GigstackClient;
use Gigstack\Http\HttpResponse;
use Gigstack\Pagination\Page;
use Gigstack\Tests\Support\MockHttpClient;
use PHPUnit\Framework\TestCase;

final class PaginationTest extends TestCase
{
    public function testNextCursorAutoPaginationPreservesFilters(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [['id' => 'cli_1'], ['id' => 'cli_2']],
                'next' => 'cursor_p2',
                'has_more' => true,
                'total_results' => 3,
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [['id' => 'cli_3']],
                'next' => null,
                'has_more' => false,
                'total_results' => 3,
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);
        $items = iterator_to_array($client->clients->listAutoPaging(['limit' => 2, 'status' => 'active']), false);

        self::assertCount(3, $items);
        self::assertSame(['cli_1', 'cli_2', 'cli_3'], array_column($items, 'id'));
        self::assertCount(2, $mock->requests);

        parse_str(parse_url($mock->requests[1]->url, PHP_URL_QUERY) ?: '', $q2);
        self::assertSame('cursor_p2', $q2['next'] ?? null);
        self::assertSame('2', $q2['limit'] ?? null);
        self::assertSame('active', $q2['status'] ?? null);
    }

    public function testCursorStyleAndNestedItemsContainer(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [
                    'items' => [['id' => 'key_1']],
                    'next_cursor' => 'nc_2',
                    'capabilities' => ['can_create' => true],
                ],
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [
                    'items' => [['id' => 'key_2']],
                    'next_cursor' => null,
                ],
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        // Single page preserves metadata
        $items = iterator_to_array($client->apiKeys->listScopedAutoPaging(['billing_account_id' => 'ba_1']), false);
        self::assertSame(['key_1', 'key_2'], array_column($items, 'id'));

        parse_str(parse_url($mock->requests[1]->url, PHP_URL_QUERY) ?: '', $q2);
        self::assertSame('nc_2', $q2['cursor'] ?? null);
        self::assertSame('ba_1', $q2['billing_account_id'] ?? null);
    }

    public function testPageBasedSearchAutoPagination(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [['id' => 'inv_1'], ['id' => 'inv_2']],
                'found' => 3,
                'page' => 1,
                'per_page' => 2,
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [['id' => 'inv_3']],
                'found' => 3,
                'page' => 2,
                'per_page' => 2,
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);
        $items = iterator_to_array($client->invoices->searchAutoPaging(['q' => 'RFC', 'limit' => 2]), false);

        self::assertSame(['inv_1', 'inv_2', 'inv_3'], array_column($items, 'id'));
        self::assertCount(2, $mock->requests);

        parse_str(parse_url($mock->requests[1]->url, PHP_URL_QUERY) ?: '', $q2);
        self::assertSame('2', $q2['page'] ?? null);
        self::assertSame('RFC', $q2['q'] ?? null);
    }

    public function testStartingAfterStyleAutoPagination(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [['uuid' => 'u_1']],
                'has_more' => true,
                'next' => 'u_1',
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [['uuid' => 'u_2']],
                'has_more' => false,
                'next' => null,
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);
        $items = iterator_to_array($client->satBulkDownload->listSatInvoicesAutoPaging(['type' => 'issued']), false);

        self::assertSame(['u_1', 'u_2'], array_column($items, 'uuid'));
        parse_str(parse_url($mock->requests[1]->url, PHP_URL_QUERY) ?: '', $q2);
        self::assertSame('u_1', $q2['starting_after'] ?? null);
        self::assertSame('issued', $q2['type'] ?? null);
    }

    public function testPagePreservesTopLevelMetadataAndImplementsCountableAndIterable(): void
    {
        $page = Page::fromResponse([
            'success' => true,
            'data' => [['id' => '1'], ['id' => '2']],
            'has_more' => true,
            'next_cursor' => 'cur_next',
            'scanned_count' => 100,
            'livemode' => false,
        ], 'cursor');

        self::assertCount(2, $page);
        self::assertFalse($page->isEmpty());
        self::assertTrue($page->hasMore);
        self::assertSame('cur_next', $page->nextCursor);
        self::assertSame(100, $page->meta['scanned_count'] ?? null);
        self::assertFalse($page->meta['livemode'] ?? null);

        $iterated = [];
        foreach ($page as $row) {
            $iterated[] = $row;
        }
        self::assertCount(2, $iterated);
    }

    public function testPageStyleStopsWhenFoundIsNullAndHasMoreIsFalse(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [['id' => 'inv_only']],
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);
        $items = iterator_to_array($client->invoices->searchAutoPaging(['q' => 'single']), false);

        self::assertSame(['inv_only'], array_column($items, 'id'));
        self::assertCount(1, $mock->requests);
    }
}
