<?php

declare(strict_types=1);

/**
 * CFDI 4.0 income invoice stamping + PDF/XML binary download example.
 *
 * Usage:
 *   export GIGSTACK_API_KEY="your_test_api_key"
 *   php examples/invoicing.php
 */

require_once __DIR__ . '/../vendor/autoload.php';

use Gigstack\Exception\ValidationException;
use Gigstack\GigstackClient;
use Gigstack\RequestOptions;

$client = new GigstackClient();

try {
    $invoice = $client->invoices->createIncome(
        params: [
            'client' => 'cli_0123456789',
            'currency' => 'MXN',
            'payment_form' => '03',
            'payment_method' => 'PUE',
            'use' => 'G03',
            'items' => [
                [
                    'description' => 'Monthly SaaS subscription',
                    'product_key' => '81112500',
                    'unit_key' => 'E48',
                    'quantity' => 1,
                    'unit_price' => 1000.00,
                ],
            ],
            'idempotency_key' => 'inv-2026-12-30-0001',
        ],
        options: new RequestOptions(timeout: 120.0),
    );

    if (is_array($invoice) && isset($invoice['id']) && is_string($invoice['id'])) {
        echo 'Stamped invoice: ' . $invoice['id'] . PHP_EOL;

        // Download raw PDF and XML bytes
        $pdf = $client->invoices->downloadPdf($invoice['id']);
        $xml = $client->invoices->downloadXml($invoice['id']);
        echo sprintf("Downloaded %s (%d bytes) and %s (%d bytes)\n", $pdf->filename, $pdf->size(), $xml->filename, $xml->size());
    }
} catch (ValidationException $e) {
    fwrite(STDERR, sprintf("Validation/CFDI error [%s]: %s\n", $e->errorCode ?? 'validation_failed', $e->getMessage()));
    exit(1);
}
