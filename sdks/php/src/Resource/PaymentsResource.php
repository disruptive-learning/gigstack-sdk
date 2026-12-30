<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Payments endpoints (30 operations).
 */
final class PaymentsResource extends AbstractResource
{
    /**
     * List payments
     *
     * GET /v2/payments (listPayments)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/payments',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for list().
     *
     * GET /v2/payments (listPayments)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/payments',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Cancel payment (deprecated DELETE)
     *
     * DELETE /v2/payments/{id} (deletePaymentsById)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $query
     */
    public function delete(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/payments/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get payment
     *
     * GET /v2/payments/{id} (getPaymentsById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update payment
     *
     * PUT /v2/payments/{id} (updatePaymentsById)
     *
     * @param array<string, mixed> $params
     */
    public function update(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/payments/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel payment
     *
     * POST /v2/payments/{id}/cancel (cancelPaymentById)
     *
     * @param array<string, mixed> $params
     */
    public function cancel(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/payments/{id}/cancel', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Mark payment as paid
     *
     * POST /v2/payments/{id}/paid (createPaymentsByIdPaid)
     *
     * @param array<string, mixed> $params
     */
    public function markPaid(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/payments/{id}/paid', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Refund payment
     *
     * POST /v2/payments/{id}/refund (createPaymentsByIdRefund)
     *
     * @param array<string, mixed> $params
     */
    public function refund(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/payments/{id}/refund', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List a payment's support documents
     *
     * GET /v2/payments/{id}/support-documents (getPaymentsByIdSupportDocuments)
     *
     * @param array<string, mixed> $query
     */
    public function listSupportDocuments(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/{id}/support-documents', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upload a payment support document
     *
     * POST /v2/payments/{id}/support-documents (createPaymentsByIdSupportDocuments)
     *
     * @param array<string, mixed> $params
     */
    public function uploadSupportDocument(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/payments/{id}/support-documents', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get a payment reminder operation
     *
     * GET /v2/payments/{paymentId}/reminder-operations/{operationId} (getPaymentReminderOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveReminderOperation(string $paymentId, string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/{paymentId}/reminder-operations/{operationId}', ['paymentId' => $paymentId, 'operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Continue a payment reminder operation
     *
     * POST /v2/payments/{paymentId}/reminder-operations/{operationId}/continue (continuePaymentReminderOperation)
     *
     * @param array<string, mixed> $params
     */
    public function continueReminderOperation(string $paymentId, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/payments/{paymentId}/reminder-operations/{operationId}/continue', ['paymentId' => $paymentId, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Reconcile a payment reminder operation
     *
     * POST /v2/payments/{paymentId}/reminder-operations/{operationId}/reconcile (reconcilePaymentReminderOperation)
     *
     * @param array<string, mixed> $params
     */
    public function reconcileReminderOperation(string $paymentId, string $operationId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/payments/{paymentId}/reminder-operations/{operationId}/reconcile', ['paymentId' => $paymentId, 'operationId' => $operationId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Prepare a payment reminder recovery
     *
     * POST /v2/payments/{paymentId}/reminder-recoveries (preparePaymentReminderRecovery)
     *
     * @param array<string, mixed> $params
     */
    public function prepareReminderRecovery(string $paymentId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/payments/{paymentId}/reminder-recoveries', ['paymentId' => $paymentId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get payment reminder configuration
     *
     * GET /v2/payments/{paymentId}/reminders (getPaymentReminderConfiguration)
     *
     * @param array<string, mixed> $query
     */
    public function getReminders(string $paymentId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/{paymentId}/reminders', ['paymentId' => $paymentId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Replace payment reminder configuration
     *
     * PUT /v2/payments/{paymentId}/reminders (replacePaymentReminderConfiguration)
     *
     * @param array<string, mixed> $params
     */
    public function replaceReminders(string $paymentId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/payments/{paymentId}/reminders', ['paymentId' => $paymentId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Health check
     *
     * GET /v2/payments/health (paymentsHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/payments/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * List reusable payment links
     *
     * GET /v2/payments/links (listPaymentLinks)
     *
     * @param array<string, mixed> $query
     */
    public function listLinks(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/payments/links',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listLinks().
     *
     * GET /v2/payments/links (listPaymentLinks)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listLinksAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/payments/links',
            paginationStyle: AutoPaginator::STYLE_CURSOR,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create reusable payment link
     *
     * POST /v2/payments/links (createPaymentLink)
     *
     * @param array<string, mixed> $params
     */
    public function createLink(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/payments/links',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Delete reusable payment link
     *
     * DELETE /v2/payments/links/{linkId} (deletePaymentLink)
     *
     * @param array<string, mixed> $params
     */
    public function deleteLink(string $linkId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/payments/links/{linkId}', ['linkId' => $linkId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get reusable payment link
     *
     * GET /v2/payments/links/{linkId} (getPaymentLink)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveLink(string $linkId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/links/{linkId}', ['linkId' => $linkId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update reusable payment link
     *
     * PATCH /v2/payments/links/{linkId} (updatePaymentLink)
     *
     * @param array<string, mixed> $params
     */
    public function updateLink(string $linkId, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: $this->buildPath('/payments/links/{linkId}', ['linkId' => $linkId]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read an authorized historical invoice or receipt
     *
     * GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId} (getPaymentLinkHistoryV2)
     *
     * @param array<string, mixed> $query
     */
    public function getLinkHistory(string $linkId, string $resourceType, string $resourceId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/links/{linkId}/history/{resourceType}/{resourceId}', ['linkId' => $linkId, 'resourceType' => $resourceType, 'resourceId' => $resourceId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read an existing authorized historical PDF or XML
     *
     * GET /v2/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType} (getPaymentLinkHistoryFileV2)
     *
     * @param array<string, mixed> $query
     */
    public function getLinkHistoryFile(string $linkId, string $resourceType, string $resourceId, string $fileType, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/links/{linkId}/history/{resourceType}/{resourceId}/files/{fileType}', ['linkId' => $linkId, 'resourceType' => $resourceType, 'resourceId' => $resourceId, 'fileType' => $fileType]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read payment-link operation
     *
     * GET /v2/payments/links/operations/{operationId} (getPaymentLinkOperation)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveLinkOperation(string $operationId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/links/operations/{operationId}', ['operationId' => $operationId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Register payment (you were already paid)
     *
     * POST /v2/payments/register (createPaymentsRegister)
     *
     * @param array<string, mixed> $params
     */
    public function register(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/payments/register',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Register a batch of payments
     *
     * POST /v2/payments/register/batch (createPaymentRegisterBatch)
     *
     * @param array<string, mixed> $params
     */
    public function createRegisterBatch(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/payments/register/batch',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get a payment batch
     *
     * GET /v2/payments/register/batch/{id} (getPaymentRegisterBatch)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveRegisterBatch(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payments/register/batch/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List the items of a payment batch
     *
     * GET /v2/payments/register/batch/{id}/items (listPaymentRegisterBatchItems)
     *
     * @param array<string, mixed> $query
     */
    public function listRegisterBatchItems(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/payments/register/batch/{id}/items', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listRegisterBatchItems().
     *
     * GET /v2/payments/register/batch/{id}/items (listPaymentRegisterBatchItems)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listRegisterBatchItemsAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/payments/register/batch/{id}/items', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Request payment (you want to get paid)
     *
     * POST /v2/payments/request (createPaymentsRequest)
     *
     * @param array<string, mixed> $params
     */
    public function request(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/payments/request',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Search payments
     *
     * GET /v2/payments/search (getPaymentsSearch)
     *
     * @param array<string, mixed> $query
     */
    public function search(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/payments/search',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for search().
     *
     * GET /v2/payments/search (getPaymentsSearch)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function searchAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/payments/search',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }
}
