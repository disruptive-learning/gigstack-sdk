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
 * Payroll endpoints (5 operations).
 */
final class PayrollResource extends AbstractResource
{
    /**
     * List payroll receipts
     *
     * GET /v2/payroll/receipts (listPayrollReceipts)
     *
     * @param array<string, mixed> $query
     */
    public function listReceipts(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/payroll/receipts',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listReceipts().
     *
     * GET /v2/payroll/receipts (listPayrollReceipts)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listReceiptsAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/payroll/receipts',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Stamp payroll receipt
     *
     * POST /v2/payroll/receipts (createPayrollReceipt)
     *
     * @param array<string, mixed> $params
     */
    public function createReceipt(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/payroll/receipts',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get payroll receipt
     *
     * GET /v2/payroll/receipts/{id} (getPayrollReceipt)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveReceipt(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payroll/receipts/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get payroll receipt XML
     *
     * GET /v2/payroll/receipts/{id}/files (getPayrollReceiptFiles)
     *
     * @param array<string, mixed> $query
     */
    public function getReceiptFiles(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/payroll/receipts/{id}/files', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Calculate payroll receipt
     *
     * POST /v2/payroll/receipts/calculate (calculatePayrollReceipt)
     *
     * @param array<string, mixed> $params
     */
    public function calculateReceipt(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/payroll/receipts/calculate',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
    /**
     * Download the stamped payroll receipt XML as raw binary bytes.
     * Supports both raw application/xml responses (format=raw) and base64-encoded JSON envelopes.
     */
    public function downloadXml(string $id, ?RequestOptions $options = null): BinaryFile
    {
        $path = $this->buildPath('/payroll/receipts/{id}/files', ['id' => $id]);
        $headers = array_merge(['Accept' => 'application/xml, application/json'], $options !== null ? $options->headers : []);
        $effectiveOptions = new RequestOptions(
            team: $options?->team,
            idempotencyKey: $options?->idempotencyKey,
            timeout: $options?->timeout,
            maxRetries: $options?->maxRetries,
            headers: $headers,
            query: $options !== null ? $options->query : [],
            retryWrites: $options !== null && $options->retryWrites,
        );

        $response = $this->sendRawRequest(
            method: 'GET',
            relativePath: $path,
            query: ['type' => 'xml', 'format' => 'raw'],
            body: null,
            options: $effectiveOptions,
            auth: Transport::AUTH_BEARER,
        );

        $contentType = strtolower($response->getHeader('content-type') ?? '');
        $trimmed = ltrim($response->body);

        if (str_contains($contentType, 'xml') || str_starts_with($trimmed, '<')) {
            $filename = $this->extractDispositionFilename(
                $response->getHeader('content-disposition'),
                $id . '.xml',
            );
            return new BinaryFile($response->body, $filename, 'application/xml');
        }

        $decoded = json_decode($response->body, true);
        $payload = is_array($decoded) && array_key_exists('data', $decoded) ? $decoded['data'] : $decoded;
        return $this->extractBase64File($payload, $id . '.xml', 'application/xml', 'xml');
    }

}
