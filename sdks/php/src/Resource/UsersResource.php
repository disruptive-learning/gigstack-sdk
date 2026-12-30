<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Users endpoints (14 operations).
 */
final class UsersResource extends AbstractResource
{
    /**
     * List users
     *
     * GET /v2/users (listUsers)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/users',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for list().
     *
     * GET /v2/users (listUsers)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/users',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create user
     *
     * POST /v2/users (createUsers)
     *
     * @param array<string, mixed> $params
     */
    public function create(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/users',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Remove a user from administered teams
     *
     * DELETE /v2/users/{id} (deleteUser)
     *
     * @param array<string, mixed> $query
     */
    public function delete(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/users/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get user
     *
     * GET /v2/users/{id} (getUsersById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update user
     *
     * PUT /v2/users/{id} (updateUsersById)
     *
     * @param array<string, mixed> $params
     */
    public function update(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/users/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Prepare one reset email
     *
     * POST /v2/users/{id}/password-reset-operations (preparePasswordResetOperation)
     *
     * @param array<string, mixed> $params
     */
    public function preparePasswordReset(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/users/{id}/password-reset-operations', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel an untouched reset preparation
     *
     * DELETE /v2/users/{id}/password-reset-operations/{operationId} (cancelPasswordResetOperation)
     *
     * @param array<string, mixed> $query
     */
    public function cancelPasswordReset(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/users/{id}/password-reset-operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read saved reset email status
     *
     * GET /v2/users/{id}/password-reset-operations/{operationId} (getPasswordResetOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrievePasswordReset(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/{id}/password-reset-operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Request the prepared reset email
     *
     * POST /v2/users/{id}/password-reset-operations/{operationId}/execute (executePasswordResetOperation)
     *
     * @param array<string, mixed> $params
     */
    public function executePasswordReset(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/users/{id}/password-reset-operations/{operationId}/execute', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Prepare privately reviewed reset recovery
     *
     * POST /v2/users/{id}/password-reset-recoveries (preparePasswordResetRecovery)
     *
     * @param array<string, mixed> $params
     */
    public function preparePasswordResetRecovery(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/users/{id}/password-reset-recoveries', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read safe reset recovery status
     *
     * GET /v2/users/{id}/password-reset-recoveries/{operationId} (getPasswordResetRecovery)
     *
     * @param array<string, mixed> $query
     */
    public function retrievePasswordResetRecovery(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/{id}/password-reset-recoveries/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Health check
     *
     * GET /v2/users/health (usersHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/users/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Legacy direct login link (deprecated)
     *
     * POST /v2/users/login-link (createUsersLoginLink)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function createLoginLink(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/users/login-link',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Retired direct password-reset email
     *
     * POST /v2/users/reset-password/{id} (resetUserPassword)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function resetPasswordLegacy(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/users/reset-password/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
