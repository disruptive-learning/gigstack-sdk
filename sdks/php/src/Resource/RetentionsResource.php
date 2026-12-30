<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Files\BinaryFile;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

/**
 * Retentions endpoints (6 operations).
 */
final class RetentionsResource extends AbstractResource
{
    /**
     * List retentions
     *
     * GET /v2/retentions (listRetentions)
     *
     * @param array<string, mixed> $query
     */
    public function list(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/retentions',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for list().
     *
     * GET /v2/retentions (listRetentions)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/retentions',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create retention
     *
     * POST /v2/retentions (createRetentions)
     *
     * @param array<string, mixed> $params
     */
    public function create(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/retentions',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel retention (deprecated DELETE)
     *
     * DELETE /v2/retentions/{id} (deleteRetentionsById)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function delete(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/retentions/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get retention
     *
     * GET /v2/retentions/{id} (getRetentionsById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/retentions/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel retention
     *
     * POST /v2/retentions/{id}/cancel (cancelRetentionById)
     *
     * @param array<string, mixed> $params
     */
    public function cancel(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/retentions/{id}/cancel', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get retention files
     *
     * GET /v2/retentions/{id}/files (getRetentionsByIdFiles)
     *
     * @param array<string, mixed> $query
     */
    public function getFiles(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/retentions/{id}/files', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
    /**
     * Download the retention PDF as raw binary bytes (decodes base64 from GET /retentions/{id}/files?file_type=pdf).
     */
    public function downloadPdf(string $id, ?RequestOptions $options = null): BinaryFile
    {
        $payload = $this->getFiles($id, ['file_type' => 'pdf'], $options);
        return $this->extractBase64File($payload, $id . '.pdf', 'application/pdf', 'pdf');
    }

    /**
     * Download the retention CFDI XML as raw binary bytes (decodes base64 from GET /retentions/{id}/files?file_type=xml).
     */
    public function downloadXml(string $id, ?RequestOptions $options = null): BinaryFile
    {
        $payload = $this->getFiles($id, ['file_type' => 'xml'], $options);
        return $this->extractBase64File($payload, $id . '.xml', 'application/xml', 'xml');
    }

}
