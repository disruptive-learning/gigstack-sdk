<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Platform payouts endpoints (5 operations).
 */
final class PlatformPayoutsResource extends AbstractResource
{
    /**
     * Upload files and plan a platform payouts run
     *
     * POST /v2/platform-payouts (createPlatformPayoutRun)
     *
     * @param array<string, mixed> $params
     */
    public function createRun(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/platform-payouts',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get a platform payouts run
     *
     * GET /v2/platform-payouts/{id} (getPlatformPayoutRun)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveRun(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/platform-payouts/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Confirm a platform payouts run for stamping
     *
     * POST /v2/platform-payouts/{id}/confirm (confirmPlatformPayoutRun)
     *
     * @param array<string, mixed> $params
     */
    public function confirmRun(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/platform-payouts/{id}/confirm', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List a platform payouts run's movements
     *
     * GET /v2/platform-payouts/{id}/movements (listPlatformPayoutMovements)
     *
     * @param array<string, mixed> $query
     */
    public function listMovements(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/platform-payouts/{id}/movements', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listMovements().
     *
     * GET /v2/platform-payouts/{id}/movements (listPlatformPayoutMovements)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listMovementsAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/platform-payouts/{id}/movements', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Health check
     *
     * GET /v2/platform-payouts/health (platformPayoutsHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/platform-payouts/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }
}
