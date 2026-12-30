<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Billing endpoints (16 operations).
 */
final class BillingResource extends AbstractResource
{
    /**
     * Start legacy account plan checkout
     *
     * POST /v2/teams/{id}/billing/checkout (accountBillingCheckout)
     *
     * @param array<string, mixed> $params
     */
    public function checkout(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/checkout', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Turn a feature on for a team (pricing v3)
     *
     * POST /v2/teams/{id}/billing/features (accountBillingFeatureActivate)
     *
     * @param array<string, mixed> $params
     */
    public function activateFeature(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/features', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Turn a feature off for a team (pricing v3)
     *
     * POST /v2/teams/{id}/billing/features/deactivate (accountBillingFeatureDeactivate)
     *
     * @param array<string, mixed> $params
     */
    public function deactivateFeature(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/features/deactivate', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read account fiscal details
     *
     * GET /v2/teams/{id}/billing/fiscal (accountBillingFiscalGet)
     *
     * @param array<string, mixed> $query
     */
    public function getFiscal(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/billing/fiscal', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update account fiscal details
     *
     * PATCH /v2/teams/{id}/billing/fiscal (accountBillingFiscalUpdate)
     *
     * @param array<string, mixed> $params
     */
    public function updateFiscal(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: $this->buildPath('/teams/{id}/billing/fiscal', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Take a team live (pricing v3)
     *
     * POST /v2/teams/{id}/billing/go-live (accountBillingGoLive)
     *
     * @param array<string, mixed> $params
     */
    public function goLive(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/go-live', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List account billing invoices
     *
     * GET /v2/teams/{id}/billing/history (accountBillingHistory)
     *
     * @param array<string, mixed> $query
     */
    public function listHistory(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/teams/{id}/billing/history', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listHistory().
     *
     * GET /v2/teams/{id}/billing/history (accountBillingHistory)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listHistoryAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/teams/{id}/billing/history', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Read billing operation
     *
     * GET /v2/teams/{id}/billing/operations/{operationId} (accountBillingOperationGet)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveOperation(string $id, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/billing/operations/{operationId}', ['id' => $id, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel an open account checkout
     *
     * POST /v2/teams/{id}/billing/operations/{operationId}/cancel (accountBillingCheckoutCancel)
     *
     * @param array<string, mixed> $params
     */
    public function cancelOperation(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/operations/{operationId}/cancel', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Reconcile billing operation
     *
     * POST /v2/teams/{id}/billing/operations/{operationId}/reconcile (accountBillingReconcile)
     *
     * @param array<string, mixed> $params
     */
    public function reconcileOperation(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/operations/{operationId}/reconcile', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Release uncertain billing operation
     *
     * POST /v2/teams/{id}/billing/operations/{operationId}/resolve (accountBillingResolve)
     *
     * @param array<string, mixed> $params
     */
    public function resolveOperation(string $id, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/operations/{operationId}/resolve', ['id' => $id, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List eligible legacy account plans
     *
     * GET /v2/teams/{id}/billing/plans (accountBillingPlans)
     *
     * @param array<string, mixed> $query
     */
    public function listPlans(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/billing/plans', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Open account billing portal
     *
     * POST /v2/teams/{id}/billing/portal (accountBillingPortal)
     *
     * @param array<string, mixed> $params
     */
    public function createPortalSession(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/portal', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read Pricing v3 prices
     *
     * GET /v2/teams/{id}/billing/prices (accountBillingPrices)
     *
     * @param array<string, mixed> $query
     */
    public function getPrices(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/billing/prices', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read account subscription and usage
     *
     * GET /v2/teams/{id}/billing/summary (accountBillingSummary)
     *
     * @param array<string, mixed> $query
     */
    public function getSummary(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/billing/summary', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upgrade legacy account subscription
     *
     * POST /v2/teams/{id}/billing/upgrade (accountBillingUpgrade)
     *
     * @param array<string, mixed> $params
     */
    public function upgrade(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/billing/upgrade', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
