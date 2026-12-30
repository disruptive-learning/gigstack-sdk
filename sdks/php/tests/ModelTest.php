<?php

declare(strict_types=1);

namespace Gigstack\Tests;

use Gigstack\Model\ApiObject;
use Gigstack\Model\Client;
use Gigstack\Model\Invoice;
use Gigstack\Model\Payment;
use Gigstack\Model\Receipt;
use Gigstack\Model\Service;
use Gigstack\Model\Team;
use Gigstack\Model\Webhook;
use PHPUnit\Framework\TestCase;

final class ModelTest extends TestCase
{
    public function testApiObjectAndCoreDtos(): void
    {
        $client = Client::fromArray([
            'id' => 'cli_1',
            'name' => 'Acme',
            'email' => 'billing@acme.mx',
            'tax_id' => 'EKU9003173C9',
            'tax_system' => '601',
        ]);
        self::assertSame('cli_1', $client->id());
        self::assertSame('Acme', $client->name());
        self::assertSame('billing@acme.mx', $client->email());
        self::assertSame('EKU9003173C9', $client->taxId());
        self::assertSame('601', $client->taxSystem());
        self::assertSame('Acme', $client['name']);
        self::assertSame('cli_1', $client->__get('id'));
        self::assertTrue($client->__isset('id'));
        self::assertTrue(isset($client['email']));
        self::assertCount(5, $client);
        self::assertSame('EKU9003173C9', json_decode(json_encode($client, JSON_THROW_ON_ERROR), true)['tax_id']);

        $invoice = Invoice::fromArray(['id' => 'inv_1', 'uuid' => 'u-1', 'status' => 'active', 'type' => 'I', 'total' => 1160.5, 'currency' => 'MXN', 'livemode' => false]);
        self::assertSame('inv_1', $invoice->id());
        self::assertSame('u-1', $invoice->uuid());
        self::assertSame('active', $invoice->status());
        self::assertSame('I', $invoice->type());
        self::assertSame(1160.5, $invoice->total());
        self::assertSame('MXN', $invoice->currency());
        self::assertFalse($invoice->livemode());

        $payment = Payment::fromArray(['id' => 'pay_1', 'status' => 'paid', 'amount' => 500, 'currency' => 'MXN', 'livemode' => true]);
        self::assertSame('pay_1', $payment->id());
        self::assertSame(500.0, $payment->total());
        self::assertTrue($payment->livemode());

        $receipt = Receipt::fromArray(['id' => 'rec_1', 'status' => 'pending', 'total' => 99.9, 'currency' => 'MXN']);
        self::assertSame('rec_1', $receipt->id());
        self::assertSame(99.9, $receipt->total());

        $service = Service::fromArray(['id' => 'srv_1', 'description' => 'Plan', 'product_key' => '81112500', 'price' => 250]);
        self::assertSame('81112500', $service->productKey());
        self::assertSame(250.0, $service->price());

        $team = Team::fromArray(['id' => 'tm_1', 'name' => 'HQ', 'rfc' => 'XAXX010101000']);
        self::assertSame('XAXX010101000', $team->taxId());

        $webhook = Webhook::fromArray(['id' => 'wh_1', 'url' => 'https://example.com/hook', 'version' => 'v2', 'mode' => 'all', 'active' => true]);
        self::assertSame('v2', $webhook->version());
        self::assertTrue($webhook->active());

        $obj = new ApiObject(['a' => 1]);
        $obj['b'] = 2;
        self::assertTrue($obj->has('b'));
        self::assertSame(2, $obj->get('b'));
        unset($obj['a']);
        self::assertSame(['b' => 2], $obj->toArray());
        self::assertSame(['b' => 2], iterator_to_array($obj));
    }
}
