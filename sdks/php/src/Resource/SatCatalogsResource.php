<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * SAT catalogs endpoints (3 operations).
 */
final class SatCatalogsResource extends AbstractResource
{
    /**
     * Health check
     *
     * GET /v2/catalogs/health (catalogsHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/catalogs/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Search SAT product keys
     *
     * GET /v2/catalogs/product-keys (getCatalogsProductKeys)
     *
     * @param array<string, mixed> $query
     */
    public function searchProductKeys(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/catalogs/product-keys',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for searchProductKeys().
     *
     * GET /v2/catalogs/product-keys (getCatalogsProductKeys)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function searchProductKeysAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/catalogs/product-keys',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Search SAT unit keys
     *
     * GET /v2/catalogs/unit-keys (getCatalogsUnitKeys)
     *
     * @param array<string, mixed> $query
     */
    public function searchUnitKeys(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/catalogs/unit-keys',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for searchUnitKeys().
     *
     * GET /v2/catalogs/unit-keys (getCatalogsUnitKeys)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function searchUnitKeysAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/catalogs/unit-keys',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }
}
