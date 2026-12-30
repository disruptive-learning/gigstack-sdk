<?php

declare(strict_types=1);

/**
 * Auto-pagination across all 4 gigstack API v2 pagination styles.
 *
 * Usage:
 *   export GIGSTACK_API_KEY="your_api_key"
 *   php examples/pagination.php
 */

require_once __DIR__ . '/../vendor/autoload.php';

use Gigstack\GigstackClient;

$client = new GigstackClient();

// 1. `next` cursor style (core resources)
$count = 0;
foreach ($client->clients->listAutoPaging(['limit' => 25]) as $customer) {
    $count++;
    if ($count >= 100) {
        break;
    }
}
echo "Iterated {$count} clients via `next` cursor.\n";

// 2. `cursor` / `next_cursor` style (webhooks, documents, logs)
foreach ($client->webhooks->listAutoPaging(['limit' => 20]) as $webhook) {
    if (is_array($webhook)) {
        echo 'Webhook: ' . ($webhook['id'] ?? 'unknown') . PHP_EOL;
    }
}

// 3. `page` style (Typesense search & SAT catalogs)
foreach ($client->satCatalogs->searchProductKeysAutoPaging(['q' => 'software', 'limit' => 20]) as $entry) {
    if (is_array($entry)) {
        echo 'SAT Product Key: ' . ($entry['key'] ?? json_encode($entry)) . PHP_EOL;
        break;
    }
}

// 4. `starting_after` style (SAT downloaded invoices)
foreach ($client->satBulkDownload->listSatInvoicesAutoPaging(['limit' => 50]) as $satInvoice) {
    if (is_array($satInvoice)) {
        echo 'SAT CFDI UUID: ' . ($satInvoice['uuid'] ?? 'unknown') . PHP_EOL;
        break;
    }
}
