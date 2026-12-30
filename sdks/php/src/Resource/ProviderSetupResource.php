<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Provider setup endpoints (4 operations).
 */
final class ProviderSetupResource extends AbstractResource
{
    /**
     * Create provider browser setup session
     *
     * POST /v2/teams/{id}/integration-connection-sessions (integrationSetupCreate)
     *
     * @param array<string, mixed> $params
     */
    public function createSession(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integration-connection-sessions', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel pending provider setup
     *
     * DELETE /v2/teams/{id}/integration-connection-sessions/{sessionId} (integrationSetupCancel)
     *
     * @param array<string, mixed> $params
     */
    public function cancelSession(string $id, string $sessionId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/integration-connection-sessions/{sessionId}', ['id' => $id, 'sessionId' => $sessionId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read provider setup outcome
     *
     * GET /v2/teams/{id}/integration-connection-sessions/{sessionId} (integrationSetupGet)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveSession(string $id, string $sessionId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/integration-connection-sessions/{sessionId}', ['id' => $id, 'sessionId' => $sessionId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Reconcile an existing provider attempt
     *
     * POST /v2/teams/{id}/integration-connection-sessions/{sessionId}/reconcile (integrationSetupReconcile)
     *
     * @param array<string, mixed> $params
     */
    public function reconcileSession(string $id, string $sessionId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/integration-connection-sessions/{sessionId}/reconcile', ['id' => $id, 'sessionId' => $sessionId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
