<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Webhooks endpoints (13 operations).
 */
final class WebhooksResource extends AbstractResource
{
    /**
     * List webhook delivery logs
     *
     * GET /v2/teams/{id}/webhook-deliveries (listWebhookDeliveryLogs)
     *
     * @param array<string, mixed> $query
     */
    public function listDeliveryLogs(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/teams/{id}/webhook-deliveries', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listDeliveryLogs().
     *
     * GET /v2/teams/{id}/webhook-deliveries (listWebhookDeliveryLogs)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listDeliveryLogsAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/teams/{id}/webhook-deliveries', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Read one webhook delivery log
     *
     * GET /v2/teams/{id}/webhook-deliveries/{logId} (getWebhookDeliveryLog)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveDeliveryLog(string $id, string $logId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/webhook-deliveries/{logId}', ['id' => $id, 'logId' => $logId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Retry a stored webhook event
     *
     * POST /v2/teams/{id}/webhook-deliveries/{logId}/retry (retryWebhookDelivery)
     *
     * @param array<string, mixed> $params
     */
    public function retryDelivery(string $id, string $logId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/webhook-deliveries/{logId}/retry', ['id' => $id, 'logId' => $logId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read a webhook operation
     *
     * GET /v2/teams/{id}/webhook-operations/{operationId} (getManualWebhookOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveManualOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/webhook-operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List webhooks
     *
     * GET /v2/webhooks (listWebhooks)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/webhooks',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for list().
     *
     * GET /v2/webhooks (listWebhooks)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/webhooks',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create webhook
     *
     * POST /v2/webhooks (createWebhooks)
     *
     * @param array<string, mixed> $params
     */
    public function create(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/webhooks',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Delete webhook
     *
     * DELETE /v2/webhooks/{id} (deleteWebhooksById)
     *
     * @param array<string, mixed> $params
     */
    public function delete(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/webhooks/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get webhook
     *
     * GET /v2/webhooks/{id} (getWebhooksById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/webhooks/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update webhook
     *
     * PUT /v2/webhooks/{id} (updateWebhooksById)
     *
     * @param array<string, mixed> $params
     */
    public function update(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/webhooks/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Send current resource state
     *
     * POST /v2/webhooks/{id}/resend-current (resendCurrentWebhook)
     *
     * @param array<string, mixed> $params
     */
    public function resendCurrent(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/webhooks/{id}/resend-current', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Send a test event
     *
     * POST /v2/webhooks/{id}/test (testManualWebhook)
     *
     * @param array<string, mixed> $params
     */
    public function test(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/webhooks/{id}/test', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read webhook configuration operation
     *
     * GET /v2/webhooks/configuration-operations/{operationId} (getWebhookConfigurationOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveConfigurationOperation(string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/webhooks/configuration-operations/{operationId}', ['operationId' => $operationId]),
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
     * GET /v2/webhooks/health (webhooksHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/webhooks/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }
}
