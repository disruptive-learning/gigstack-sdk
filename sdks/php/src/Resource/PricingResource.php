<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Pricing endpoints (1 operations).
 */
final class PricingResource extends AbstractResource
{
    /**
     * Read the public price list
     *
     * GET /v2/pricing (getPublicPrices)
     *
     * @param array<string, mixed> $query
     */
    public function get(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/pricing',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
