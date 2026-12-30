<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Account approvals endpoints (7 operations).
 */
final class AccountApprovalsResource extends AbstractResource
{
    /**
     * Prepare an account approval
     *
     * POST /v2/users/me/account-approvals (prepareAccountApproval)
     *
     * @param array<string, mixed> $params
     */
    public function prepare(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/users/me/account-approvals',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel a pending account approval
     *
     * DELETE /v2/users/me/account-approvals/{id} (cancelAccountApproval)
     *
     * @param array<string, mixed> $query
     */
    public function cancel(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/users/me/account-approvals/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read an account approval
     *
     * GET /v2/users/me/account-approvals/{id} (getAccountApproval)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/me/account-approvals/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Reconcile managed identity provisioning evidence
     *
     * POST /v2/users/me/account-approvals/{id}/reconcile (reconcileAccountApproval)
     *
     * @param array<string, mixed> $params
     */
    public function reconcile(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/users/me/account-approvals/{id}/reconcile', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Revoke an account invitation
     *
     * DELETE /v2/users/me/account-invitations/{id} (revokeAccountInvitation)
     *
     * @param array<string, mixed> $params
     */
    public function revokeInvitation(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/users/me/account-invitations/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read an account invitation
     *
     * GET /v2/users/me/account-invitations/{id} (getAccountInvitation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveInvitation(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/me/account-invitations/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Resend an account invitation
     *
     * POST /v2/users/me/account-invitations/{id}/resend (resendAccountInvitation)
     *
     * @param array<string, mixed> $params
     */
    public function resendInvitation(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/users/me/account-invitations/{id}/resend', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
