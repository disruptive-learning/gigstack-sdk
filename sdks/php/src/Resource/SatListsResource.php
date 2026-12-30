<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * SAT lists endpoints (3 operations).
 */
final class SatListsResource extends AbstractResource
{
    /**
     * List SAT lists and sync status
     *
     * GET /v2/sat-lists (listSatLists)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/sat-lists',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Consult the SAT "Opinión del Cumplimiento" (32-D) for an RFC
     *
     * GET /v2/sat-lists/32d/{rfc} (getSatOpinion32dByRfc)
     *
     * @param array<string, mixed> $query
     */
    public function getOpinion32d(string $rfc, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/sat-lists/32d/{rfc}', ['rfc' => $rfc]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Check an RFC against the SAT lists
     *
     * GET /v2/sat-lists/check/{rfc} (getSatListsCheckByRfc)
     *
     * @param array<string, mixed> $query
     */
    public function checkRfc(string $rfc, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/sat-lists/check/{rfc}', ['rfc' => $rfc]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
