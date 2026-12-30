<?php

declare(strict_types=1);

/**
 * Webhook signature verification example (Scheme A standard Svix-style & Scheme B legacy).
 *
 * Usage:
 *   php examples/webhooks.php
 */

require_once __DIR__ . '/../vendor/autoload.php';

use Gigstack\Exception\WebhookSignatureException;
use Gigstack\Webhooks;

// Scheme A — Standard Svix-style webhook (uses the COMPLETE `whsec_...` UTF-8 secret)
$schemeAPayload = '{"id":"log_1--wh_1","type":"invoice.created","created":1767225600000,"livemode":false,"data":{"object":{"id":"inv_123"}}}';
$schemeAHeaders = [
    'Webhook-Id' => 'msg_01J9GIGSTACKTEST',
    'Webhook-Timestamp' => '1767225600',
    'Webhook-Signature' => 'v1,bchCl+YfrnFlzYFAeCqBk02CT1unPvAYoteanzGOmes=',
];
$schemeASecret = 'whsec_test_gigstack_signing_secret_0123456789';

try {
    $eventA = Webhooks::constructEvent(
        payload: $schemeAPayload,
        headers: $schemeAHeaders,
        secret: $schemeASecret,
        toleranceSeconds: 300,
        now: 1767225720,
    );
    echo 'Verified Scheme A event: ' . ($eventA['type'] ?? 'unknown') . PHP_EOL;
} catch (WebhookSignatureException $e) {
    fwrite(STDERR, 'Scheme A verification failed: ' . $e->getMessage() . PHP_EOL);
    exit(1);
}

// Scheme B — Legacy X-Gigstack-Signature (SAT & batch completion events)
$schemeBPayload = '{"id":"evt_0123456789abcdef","event":"sat.invoice.synced","created_at":1767225600,"data":{"uuid":"12345678-1234-1234-1234-1234567890ab"}}';
$schemeBHeaders = [
    'X-Gigstack-Signature' => 'sha256=6f020f15594fa2f3f644d9f2e4f09ac09d75f4ab8ef9a3cffe2b813b8fd421fa',
    'X-Gigstack-Event' => 'sat.invoice.synced',
];
$schemeBSecret = 'legacy_webhook_secret_0123456789';

$eventB = Webhooks::constructEvent($schemeBPayload, $schemeBHeaders, $schemeBSecret);
echo 'Verified Scheme B event: ' . ($eventB['event'] ?? 'unknown') . PHP_EOL;
