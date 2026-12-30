<?php

declare(strict_types=1);

/**
 * Quickstart example for the gigstack PHP SDK.
 *
 * Usage:
 *   export GIGSTACK_API_KEY="your_api_key"
 *   php examples/quickstart.php
 */

require_once __DIR__ . '/../vendor/autoload.php';

use Gigstack\Exception\GigstackException;
use Gigstack\GigstackClient;

// Reads GIGSTACK_API_KEY, GIGSTACK_BASE_URL, and GIGSTACK_TEAM automatically.
$client = new GigstackClient();

try {
    // Public health check (works even without an API key)
    $health = $client->invoices->health();
    echo 'API health: ' . json_encode($health) . PHP_EOL;

    // List first 5 clients
    $page = $client->clients->list(['limit' => 5]);
    echo sprintf("Retrieved %d client(s) (has_more=%s)\n", count($page), $page->hasMore ? 'true' : 'false');

    foreach ($page as $customer) {
        if (is_array($customer)) {
            echo ' - ' . ($customer['id'] ?? 'unknown') . ': ' . ($customer['name'] ?? '') . PHP_EOL;
        }
    }
} catch (GigstackException $e) {
    fwrite(STDERR, sprintf("gigstack error [%s] (HTTP %s): %s\n", $e->errorCode ?? 'unknown', (string) ($e->statusCode ?? 'n/a'), $e->getMessage()));
    exit(1);
}
