<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Email domain endpoints (7 operations).
 */
final class EmailDomainResource extends AbstractResource
{
    /**
     * Remove current custom email domain
     *
     * DELETE /v2/teams/{id}/email-domain (emailDomainRemove)
     *
     * @param array<string, mixed> $params
     */
    public function remove(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/email-domain', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read custom email domain and DNS state
     *
     * GET /v2/teams/{id}/email-domain (emailDomainGet)
     *
     * @param array<string, mixed> $query
     */
    public function get(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/email-domain', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Set custom email domain
     *
     * PUT /v2/teams/{id}/email-domain (emailDomainSet)
     *
     * @param array<string, mixed> $params
     */
    public function set(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/teams/{id}/email-domain', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read email-domain operation
     *
     * GET /v2/teams/{id}/email-domain/operations/{operationId} (emailDomainOperationGet)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/email-domain/operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Reconcile email-domain operation without replay
     *
     * POST /v2/teams/{id}/email-domain/operations/{operationId}/reconcile (emailDomainOperationReconcile)
     *
     * @param array<string, mixed> $params
     */
    public function reconcileOperation(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/email-domain/operations/{operationId}/reconcile', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Release unresolved email-domain operation
     *
     * POST /v2/teams/{id}/email-domain/operations/{operationId}/resolve (emailDomainOperationResolve)
     *
     * @param array<string, mixed> $params
     */
    public function resolveOperation(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/email-domain/operations/{operationId}/resolve', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Validate custom email DNS
     *
     * POST /v2/teams/{id}/email-domain/validate (emailDomainValidate)
     *
     * @param array<string, mixed> $params
     */
    public function validate(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/email-domain/validate', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
