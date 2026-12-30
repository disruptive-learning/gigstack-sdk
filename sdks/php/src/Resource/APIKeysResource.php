<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * API keys endpoints (12 operations).
 */
final class APIKeysResource extends AbstractResource
{
    /**
     * List API credential metadata
     *
     * GET /v2/api-keys (listApiCredentials)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/api-keys',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for list().
     *
     * GET /v2/api-keys (listApiCredentials)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/api-keys',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Retired: Create live and test API credentials
     *
     * POST /v2/api-keys (createApiCredentials)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function create(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/api-keys',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Revoke an API credential
     *
     * DELETE /v2/api-keys/{keyId} (revokeApiCredential)
     *
     * @param array<string, mixed> $query
     */
    public function revoke(string $keyId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/api-keys/{keyId}', ['keyId' => $keyId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Revoke legacy team API and MCP credentials
     *
     * POST /v2/api-keys/emergency-revoke (emergencyRevokeApiCredentials)
     *
     * @param array<string, mixed> $params
     */
    public function emergencyRevoke(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/api-keys/emergency-revoke',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Retired: Rotate live and test API credentials
     *
     * POST /v2/api-keys/rotate (rotateApiCredentials)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function rotate(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/api-keys/rotate',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * List named and legacy key metadata
     *
     * GET /v2/users/me/scoped-api-keys (listScopedApiKeys)
     *
     * @param array<string, mixed> $query
     */
    public function listScoped(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/users/me/scoped-api-keys',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listScoped().
     *
     * GET /v2/users/me/scoped-api-keys (listScopedApiKeys)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listScopedAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/users/me/scoped-api-keys',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Revoke only one authorized key with a persisted operation UUID
     *
     * DELETE /v2/users/me/scoped-api-keys/{keyId} (revokeScopedApiKey)
     *
     * @param array<string, mixed> $params
     */
    public function revokeScoped(string $keyId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/users/me/scoped-api-keys/{keyId}', ['keyId' => $keyId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read exact safe key scope and permissions
     *
     * GET /v2/users/me/scoped-api-keys/{keyId} (getScopedApiKey)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveScoped(string $keyId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/me/scoped-api-keys/{keyId}', ['keyId' => $keyId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read safe per-key lifecycle audit
     *
     * GET /v2/users/me/scoped-api-keys/{keyId}/audit (listScopedApiKeyAudit)
     *
     * @param array<string, mixed> $query
     */
    public function listScopedAudit(string $keyId, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/users/me/scoped-api-keys/{keyId}/audit', ['keyId' => $keyId]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listScopedAudit().
     *
     * GET /v2/users/me/scoped-api-keys/{keyId}/audit (listScopedApiKeyAudit)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listScopedAuditAutoPaging(string $keyId, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/users/me/scoped-api-keys/{keyId}/audit', ['keyId' => $keyId]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Read saved owner scoped-key emergency status
     *
     * GET /v2/users/me/scoped-api-keys/emergency-revocations/{operationId} (getScopedApiKeyEmergencyRevocation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveScopedEmergencyRevocation(string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/me/scoped-api-keys/emergency-revocations/{operationId}', ['operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Revoke all billing-account scoped keys with a saved operation UUID
     *
     * POST /v2/users/me/scoped-api-keys/emergency-revoke (emergencyRevokeScopedApiKeys)
     *
     * @param array<string, mixed> $params
     */
    public function emergencyRevokeScoped(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/users/me/scoped-api-keys/emergency-revoke',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read eligible exact team/action/manager policy
     *
     * GET /v2/users/me/scoped-api-keys/policy (getScopedApiKeyPolicy)
     *
     * @param array<string, mixed> $query
     */
    public function getScopedPolicy(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/users/me/scoped-api-keys/policy',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
