<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Teams endpoints (44 operations).
 */
final class TeamsResource extends AbstractResource
{
    /**
     * List teams
     *
     * GET /v2/teams (listTeams)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/teams',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for list().
     *
     * GET /v2/teams (listTeams)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/teams',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create team
     *
     * POST /v2/teams (createTeams)
     *
     * @param array<string, mixed> $params
     */
    public function create(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/teams',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Delete team
     *
     * DELETE /v2/teams/{id} (deleteTeamsById)
     *
     * @param array<string, mixed> $query
     */
    public function delete(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get team
     *
     * GET /v2/teams/{id} (getTeamsById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update team
     *
     * PUT /v2/teams/{id} (updateTeamsById)
     *
     * @param array<string, mixed> $params
     */
    public function update(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/teams/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Add team member
     *
     * POST /v2/teams/{id}/add-member (createTeamsByIdAddMember)
     *
     * @param array<string, mixed> $params
     */
    public function addMember(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/add-member', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List API logs
     *
     * GET /v2/teams/{id}/api-logs (listApiLogs)
     *
     * @param array<string, mixed> $query
     */
    public function listApiLogs(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/teams/{id}/api-logs', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listApiLogs().
     *
     * GET /v2/teams/{id}/api-logs (listApiLogs)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listApiLogsAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/teams/{id}/api-logs', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Read one API log
     *
     * GET /v2/teams/{id}/api-logs/{logId} (getApiLog)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveApiLog(string $id, string $logId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/api-logs/{logId}', ['id' => $id, 'logId' => $logId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Prepare a customer portal operation
     *
     * POST /v2/teams/{id}/customer-portal-operations (prepareCustomerPortalOperation)
     *
     * @param array<string, mixed> $params
     */
    public function prepareCustomerPortalOperation(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/customer-portal-operations', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel a customer portal operation
     *
     * DELETE /v2/teams/{id}/customer-portal-operations/{operationId} (cancelCustomerPortalOperation)
     *
     * @param array<string, mixed> $query
     */
    public function cancelCustomerPortalOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/customer-portal-operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get a customer portal operation
     *
     * GET /v2/teams/{id}/customer-portal-operations/{operationId} (getCustomerPortalOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveCustomerPortalOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/customer-portal-operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Deactivate a business (dar de baja)
     *
     * POST /v2/teams/{id}/deactivate (deactivateTeam)
     *
     * @param array<string, mixed> $params
     */
    public function deactivate(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/deactivate', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read email template defaults
     *
     * GET /v2/teams/{id}/email-templates (getTeamEmailTemplates)
     *
     * @param array<string, mixed> $query
     */
    public function getEmailTemplates(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/email-templates', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List team invitations
     *
     * GET /v2/teams/{id}/invitations (listTeamInvitations)
     *
     * @param array<string, mixed> $query
     */
    public function listInvitations(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/invitations', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Invite a member
     *
     * POST /v2/teams/{id}/invitations (createTeamInvitation)
     *
     * @param array<string, mixed> $params
     */
    public function createInvitation(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/invitations', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Revoke team invitation
     *
     * DELETE /v2/teams/{id}/invitations/{inviteId} (revokeTeamInvitation)
     *
     * @param array<string, mixed> $query
     */
    public function revokeInvitation(string $id, string $inviteId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/invitations/{inviteId}', ['id' => $id, 'inviteId' => $inviteId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get team invitation
     *
     * GET /v2/teams/{id}/invitations/{inviteId} (getTeamInvitation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveInvitation(string $id, string $inviteId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/invitations/{inviteId}', ['id' => $id, 'inviteId' => $inviteId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Resend invitation email
     *
     * POST /v2/teams/{id}/invitations/{inviteId}/resend (resendTeamInvitation)
     *
     * @param array<string, mixed> $params
     */
    public function resendInvitation(string $id, string $inviteId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/invitations/{inviteId}/resend', ['id' => $id, 'inviteId' => $inviteId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Prepare an invoice portal operation
     *
     * POST /v2/teams/{id}/invoice-portal-operations (prepareInvoicePortalOperation)
     *
     * @param array<string, mixed> $params
     */
    public function prepareInvoicePortalOperation(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/invoice-portal-operations', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel an invoice portal operation
     *
     * DELETE /v2/teams/{id}/invoice-portal-operations/{operationId} (cancelInvoicePortalOperation)
     *
     * @param array<string, mixed> $query
     */
    public function cancelInvoicePortalOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/invoice-portal-operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get an invoice portal operation
     *
     * GET /v2/teams/{id}/invoice-portal-operations/{operationId} (getInvoicePortalOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveInvoicePortalOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/invoice-portal-operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Sign manifest document
     *
     * POST /v2/teams/{id}/manifest/sign (createTeamsByIdManifestSign)
     *
     * @param array<string, mixed> $params
     */
    public function signManifest(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/manifest/sign', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List team members
     *
     * GET /v2/teams/{id}/members (listTeamMembers)
     *
     * @param array<string, mixed> $query
     */
    public function listMembers(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/members', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Remove team member
     *
     * DELETE /v2/teams/{id}/members/{memberId} (removeTeamMember)
     *
     * @param array<string, mixed> $query
     */
    public function removeMember(string $id, string $memberId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/members/{memberId}', ['id' => $id, 'memberId' => $memberId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update member role or permissions
     *
     * PATCH /v2/teams/{id}/members/{memberId} (updateTeamMember)
     *
     * @param array<string, mixed> $params
     */
    public function updateMember(string $id, string $memberId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: $this->buildPath('/teams/{id}/members/{memberId}', ['id' => $id, 'memberId' => $memberId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get team onboarding status
     *
     * GET /v2/teams/{id}/onboarding (getTeamsByIdOnboarding)
     *
     * @param array<string, mixed> $query
     */
    public function getOnboarding(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/onboarding', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get team onboarding URL
     *
     * GET /v2/teams/{id}/onboarding-url (getTeamsByIdOnboardingUrl)
     *
     * @param array<string, mixed> $query
     */
    public function getOnboardingUrl(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/onboarding-url', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Create a portal access token
     *
     * POST /v2/teams/{id}/portal-access-token (createTeamsByIdPortalAccessToken)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function createPortalAccessToken(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/portal-access-token', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Reactivate a business
     *
     * POST /v2/teams/{id}/reactivate (reactivateTeam)
     *
     * @param array<string, mixed> $params
     */
    public function reactivate(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/reactivate', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Remove team member (deprecated)
     *
     * POST /v2/teams/{id}/remove-member (createTeamsByIdRemoveMember)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function removeMemberLegacy(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/remove-member', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upload SAT CSD certificates
     *
     * POST /v2/teams/{id}/sat-connection (createTeamsByIdSatConnection)
     *
     * @param array<string, mixed> $params
     */
    public function connectSat(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/sat-connection', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get team series
     *
     * GET /v2/teams/{id}/series (getTeamsByIdSeries)
     *
     * @param array<string, mixed> $query
     */
    public function getSeries(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/series', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Create team series
     *
     * POST /v2/teams/{id}/series (createTeamsByIdSeries)
     *
     * @param array<string, mixed> $params
     */
    public function createSeries(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/series', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update team series
     *
     * PUT /v2/teams/{id}/series/{seriesId} (updateTeamsByIdSeriesBySeriesId)
     *
     * @param array<string, mixed> $params
     */
    public function updateSeries(string $id, string $seriesId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/teams/{id}/series/{seriesId}', ['id' => $id, 'seriesId' => $seriesId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get team settings
     *
     * GET /v2/teams/{id}/settings (getTeamSettings)
     *
     * @param array<string, mixed> $query
     */
    public function getSettings(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/settings', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update team settings
     *
     * PUT /v2/teams/{id}/settings (updateTeamsByIdSettings)
     *
     * @param array<string, mixed> $params
     */
    public function updateSettings(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/teams/{id}/settings', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Transfer team ownership
     *
     * POST /v2/teams/{id}/transfer-ownership (transferTeamOwnership)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function transferOwnership(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/transfer-ownership', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Create vendor account
     *
     * POST /v2/teams/{id}/vendors (createVendorV2)
     *
     * @param array<string, mixed> $params
     */
    public function createVendor(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/vendors', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read safe vendor capability status
     *
     * GET /v2/teams/{id}/vendors/{vendorId}/onboarding-capability (getVendorOnboardingCapabilityV2)
     *
     * @param array<string, mixed> $query
     */
    public function getVendorOnboardingCapability(string $id, string $vendorId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/vendors/{vendorId}/onboarding-capability', ['id' => $id, 'vendorId' => $vendorId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read vendor creation operation
     *
     * GET /v2/teams/{id}/vendors/operations/{operationId} (getVendorCreationOperationV2)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveVendorOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/vendors/operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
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
     * GET /v2/teams/health (teamsHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/teams/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Accept team invitation
     *
     * POST /v2/teams/invitations/accept (acceptTeamInvitation)
     *
     * @param array<string, mixed> $params
     */
    public function acceptInvitation(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/teams/invitations/accept',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Decline team invitation
     *
     * POST /v2/teams/invitations/decline (declineTeamInvitation)
     *
     * @param array<string, mixed> $params
     */
    public function declineInvitation(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/teams/invitations/decline',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List current recipient invitation inbox
     *
     * GET /v2/teams/invitations/inbox (listRecipientInvitations)
     *
     * @param array<string, mixed> $query
     */
    public function listInboxInvitations(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/teams/invitations/inbox',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listInboxInvitations().
     *
     * GET /v2/teams/invitations/inbox (listRecipientInvitations)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listInboxInvitationsAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/teams/invitations/inbox',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }
}
