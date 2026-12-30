<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Your account endpoints (13 operations).
 */
final class YourAccountResource extends AbstractResource
{
    /**
     * Read your account profile
     *
     * GET /v2/users/me (getSelfProfile)
     *
     * @param array<string, mixed> $query
     */
    public function getProfile(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/users/me',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update your account profile
     *
     * PATCH /v2/users/me (updateSelfProfile)
     *
     * @param array<string, mixed> $params
     */
    public function updateProfile(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: '/users/me',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Select your active team or billing account
     *
     * POST /v2/users/me/active-context (selectSelfActiveContext)
     *
     * @param array<string, mixed> $params
     */
    public function selectActiveContext(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/users/me/active-context',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List your MCP token metadata
     *
     * GET /v2/users/me/mcp-tokens (listSelfMcpTokens)
     *
     * @param array<string, mixed> $query
     */
    public function listMcpTokens(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/users/me/mcp-tokens',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Retired: Create a personal MCP token
     *
     * POST /v2/users/me/mcp-tokens (createSelfMcpToken)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function createMcpToken(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/users/me/mcp-tokens',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Revoke a personal MCP token
     *
     * DELETE /v2/users/me/mcp-tokens/{keyId} (revokeSelfMcpToken)
     *
     * @param array<string, mixed> $query
     */
    public function revokeMcpToken(string $keyId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/users/me/mcp-tokens/{keyId}', ['keyId' => $keyId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List your notifications
     *
     * GET /v2/users/me/notifications (listSelfNotifications)
     *
     * @param array<string, mixed> $query
     */
    public function listNotifications(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/users/me/notifications',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listNotifications().
     *
     * GET /v2/users/me/notifications (listSelfNotifications)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listNotificationsAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/users/me/notifications',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Dismiss a notification
     *
     * DELETE /v2/users/me/notifications/{notificationId} (dismissSelfNotification)
     *
     * @param array<string, mixed> $query
     */
    public function dismissNotification(string $notificationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/users/me/notifications/{notificationId}', ['notificationId' => $notificationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Mark one notification as read
     *
     * POST /v2/users/me/notifications/{notificationId}/read (markSelfNotificationRead)
     *
     * @param array<string, mixed> $params
     */
    public function markNotificationRead(string $notificationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/users/me/notifications/{notificationId}/read', ['notificationId' => $notificationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Mark your notifications as read
     *
     * POST /v2/users/me/notifications/read-all (markSelfNotificationsRead)
     *
     * @param array<string, mixed> $params
     */
    public function markAllNotificationsRead(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/users/me/notifications/read-all',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Count your unread notifications
     *
     * GET /v2/users/me/notifications/unread-count (countSelfUnreadNotifications)
     *
     * @param array<string, mixed> $query
     */
    public function countUnreadNotifications(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/users/me/notifications/unread-count',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read your team preferences
     *
     * GET /v2/users/me/preferences/{teamId} (getSelfPreferences)
     *
     * @param array<string, mixed> $query
     */
    public function getPreferences(string $teamId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/users/me/preferences/{teamId}', ['teamId' => $teamId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update your team preferences
     *
     * PATCH /v2/users/me/preferences/{teamId} (updateSelfPreferences)
     *
     * @param array<string, mixed> $params
     */
    public function updatePreferences(string $teamId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: $this->buildPath('/users/me/preferences/{teamId}', ['teamId' => $teamId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
