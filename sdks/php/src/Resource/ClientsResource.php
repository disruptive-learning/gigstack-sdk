<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Clients endpoints (14 operations).
 */
final class ClientsResource extends AbstractResource
{
    /**
     * List clients
     *
     * GET /v2/clients (listClients)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/clients',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for list().
     *
     * GET /v2/clients (listClients)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/clients',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create client
     *
     * POST /v2/clients (createClients)
     *
     * @param array<string, mixed> $params
     */
    public function create(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/clients',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Delete client
     *
     * DELETE /v2/clients/{id} (deleteClientsById)
     *
     * @param array<string, mixed> $query
     */
    public function delete(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/clients/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get client
     *
     * GET /v2/clients/{id} (getClientsById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/clients/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update client
     *
     * PUT /v2/clients/{id} (updateClientsById)
     *
     * @param array<string, mixed> $params
     */
    public function update(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/clients/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Stamp pending receipts
     *
     * POST /v2/clients/{id}/stamp-pending-receipts (stampClientPendingReceipts)
     *
     * @param array<string, mixed> $params
     */
    public function stampPendingReceipts(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/clients/{id}/stamp-pending-receipts', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List a client's support documents
     *
     * GET /v2/clients/{id}/support-documents (getClientsByIdSupportDocuments)
     *
     * @param array<string, mixed> $query
     */
    public function listSupportDocuments(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/clients/{id}/support-documents', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upload a client support document
     *
     * POST /v2/clients/{id}/support-documents (createClientsByIdSupportDocuments)
     *
     * @param array<string, mixed> $params
     */
    public function uploadSupportDocument(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/clients/{id}/support-documents', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Validate client fiscal information
     *
     * POST /v2/clients/{id}/validate (validateClientById)
     *
     * @param array<string, mixed> $params
     */
    public function validate(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/clients/{id}/validate', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upload CSF PDF to create or update client
     *
     * POST /v2/clients/csf (createClientsCsf)
     *
     * @param array<string, mixed> $params
     */
    public function uploadCsf(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/clients/csf',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get client customer portal access token
     *
     * POST /v2/clients/customerportal (createClientsCustomerportal)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function createCustomerPortal(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/clients/customerportal',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Health check
     *
     * GET /v2/clients/health (clientsHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/clients/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Search clients
     *
     * GET /v2/clients/search (getClientsSearch)
     *
     * @param array<string, mixed> $query
     */
    public function search(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/clients/search',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for search().
     *
     * GET /v2/clients/search (getClientsSearch)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function searchAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/clients/search',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Validate client fiscal information (deprecated path)
     *
     * POST /v2/clients/validate/{id} (createClientsValidateById)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function validateLegacy(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/clients/validate/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
