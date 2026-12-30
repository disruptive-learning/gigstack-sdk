<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Google Sheets endpoints (12 operations).
 */
final class GoogleSheetsResource extends AbstractResource
{
    /**
     * Disconnect Google Sheets (deprecated DELETE)
     *
     * DELETE /v2/sheets (disconnectSheets)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $query
     */
    public function disconnectLegacy(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: '/sheets',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get Google Sheets connection status
     *
     * GET /v2/sheets (getSheetsConnection)
     *
     * @param array<string, mixed> $query
     */
    public function getConnection(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/sheets',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Connect a Google spreadsheet
     *
     * POST /v2/sheets/connect (connectSheets)
     *
     * @param array<string, mixed> $params
     */
    public function connect(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/sheets/connect',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect Google Sheets
     *
     * POST /v2/sheets/disconnect (disconnectGoogleSheets)
     *
     * @param array<string, mixed> $params
     */
    public function disconnect(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/sheets/disconnect',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Enable Google Sheets imports
     *
     * POST /v2/sheets/enable (enableSheets)
     *
     * @param array<string, mixed> $params
     */
    public function enable(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/sheets/enable',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List mappable Google Sheets fields
     *
     * GET /v2/sheets/fields (getSheetsFields)
     *
     * @param array<string, mixed> $query
     */
    public function getFields(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/sheets/fields',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Refresh Google Sheets headers
     *
     * GET /v2/sheets/headers (refreshSheetsHeaders)
     *
     * @param array<string, mixed> $query
     */
    public function refreshHeaders(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/sheets/headers',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Save a Google Sheets import mapping
     *
     * PUT /v2/sheets/mapping (updateSheetsMapping)
     *
     * @param array<string, mixed> $params
     */
    public function updateMapping(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: '/sheets/mapping',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Pause Google Sheets imports
     *
     * POST /v2/sheets/pause (pauseSheets)
     *
     * @param array<string, mixed> $params
     */
    public function pause(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/sheets/pause',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Preview a Google Sheets import
     *
     * POST /v2/sheets/preview (previewSheets)
     *
     * @param array<string, mixed> $params
     */
    public function preview(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/sheets/preview',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List the latest Google Sheets row outcomes
     *
     * GET /v2/sheets/rows (listSheetsRows)
     *
     * @param array<string, mixed> $query
     */
    public function listRows(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/sheets/rows',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Queue a Google Sheets sync
     *
     * POST /v2/sheets/sync (syncSheets)
     *
     * @param array<string, mixed> $params
     */
    public function sync(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/sheets/sync',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
