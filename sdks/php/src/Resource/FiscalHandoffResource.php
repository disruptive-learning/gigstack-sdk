<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Fiscal handoff endpoints (5 operations).
 */
final class FiscalHandoffResource extends AbstractResource
{
    /**
     * Read safe team fiscal status
     *
     * GET /v2/teams/{id}/fiscal-status (getTeamFiscalStatus)
     *
     * @param array<string, mixed> $query
     */
    public function getFiscalStatus(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/fiscal-status', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Create a secure fiscal upload session
     *
     * POST /v2/teams/{id}/fiscal-upload-sessions (createFiscalUploadSession)
     *
     * @param array<string, mixed> $params
     */
    public function createUploadSession(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/fiscal-upload-sessions', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel a pending fiscal upload session
     *
     * DELETE /v2/teams/{id}/fiscal-upload-sessions/{sessionId} (cancelFiscalUploadSession)
     *
     * @param array<string, mixed> $query
     */
    public function cancelUploadSession(string $id, string $sessionId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/fiscal-upload-sessions/{sessionId}', ['id' => $id, 'sessionId' => $sessionId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read a fiscal upload session
     *
     * GET /v2/teams/{id}/fiscal-upload-sessions/{sessionId} (getFiscalUploadSession)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveUploadSession(string $id, string $sessionId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/fiscal-upload-sessions/{sessionId}', ['id' => $id, 'sessionId' => $sessionId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Reconcile a fiscal upload outcome
     *
     * POST /v2/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile (reconcileFiscalUploadSession)
     *
     * @param array<string, mixed> $params
     */
    public function reconcileUploadSession(string $id, string $sessionId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/fiscal-upload-sessions/{sessionId}/reconcile', ['id' => $id, 'sessionId' => $sessionId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
