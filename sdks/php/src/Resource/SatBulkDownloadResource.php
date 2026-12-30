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
 * SAT bulk download endpoints (30 operations).
 */
final class SatBulkDownloadResource extends AbstractResource
{
    /**
     * Activate Descarga Masiva SAT
     *
     * POST /v2/invoices/download/activate (createInvoicesDownloadActivate)
     *
     * @param array<string, mixed> $params
     */
    public function activate(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/activate',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Check activation status
     *
     * GET /v2/invoices/download/activate/status (getInvoicesDownloadActivateStatus)
     *
     * @param array<string, mixed> $query
     */
    public function getActivationStatus(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/download/activate/status',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Disconnect the CIEC
     *
     * DELETE /v2/invoices/download/ciec (deleteInvoicesDownloadCiec)
     *
     * @param array<string, mixed> $query
     */
    public function deleteCiec(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: '/invoices/download/ciec',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get the CIEC connection status
     *
     * GET /v2/invoices/download/ciec (getInvoicesDownloadCiec)
     *
     * @param array<string, mixed> $query
     */
    public function getCiec(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/download/ciec',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Connect with the SAT password (CIEC)
     *
     * POST /v2/invoices/download/ciec (createInvoicesDownloadCiec)
     *
     * @param array<string, mixed> $params
     */
    public function connectCiec(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/ciec',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Deactivate Descarga Masiva SAT
     *
     * POST /v2/invoices/download/deactivate (createInvoicesDownloadDeactivate)
     *
     * @param array<string, mixed> $params
     */
    public function deactivate(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/deactivate',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Debug registration status
     *
     * GET /v2/invoices/download/debug (getInvoicesDownloadDebug)
     *
     * @param array<string, mixed> $query
     */
    public function getDebug(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/download/debug',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Enable SAT sync
     *
     * POST /v2/invoices/download/enable-sync (createInvoicesDownloadEnableSync)
     *
     * @param array<string, mixed> $params
     */
    public function enableSync(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/enable-sync',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upload FIEL credentials
     *
     * POST /v2/invoices/download/fiel (createInvoicesDownloadFiel)
     *
     * @param array<string, mixed> $params
     */
    public function uploadFiel(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/fiel',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Download XMLs for chosen CFDIs
     *
     * POST /v2/invoices/download/import (importInvoicesDownload)
     *
     * @param array<string, mixed> $params
     */
    public function importInvoices(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/import',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get single invoice from SAT
     *
     * GET /v2/invoices/download/invoice/{uuid} (getInvoicesDownloadInvoiceByUuid)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveDownloadedInvoice(string $uuid, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/download/invoice/{uuid}', ['uuid' => $uuid]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List recent preview and import jobs
     *
     * GET /v2/invoices/download/jobs (listInvoicesDownloadJobs)
     *
     * @param array<string, mixed> $query
     */
    public function listJobs(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/download/jobs',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get one job with per-window detail
     *
     * GET /v2/invoices/download/jobs/{id} (getInvoicesDownloadJob)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveJob(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/download/jobs/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Stop a running job
     *
     * POST /v2/invoices/download/jobs/{id}/cancel (cancelInvoicesDownloadJob)
     *
     * @param array<string, mixed> $params
     */
    public function cancelJob(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/download/jobs/{id}/cancel', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Download XML package
     *
     * GET /v2/invoices/download/package/{package_id} (getInvoicesDownloadPackageByPackageId)
     *
     * @param array<string, mixed> $query
     */
    public function retrievePackage(string $packageId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/download/package/{package_id}', ['package_id' => $packageId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Connect FIEL credentials from a PFX file
     *
     * POST /v2/invoices/download/pfx (connectFielPfx)
     *
     * @param array<string, mixed> $params
     */
    public function connectFielPfx(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/pfx',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Preview a range of SAT history before paying for it
     *
     * POST /v2/invoices/download/preview (createInvoicesDownloadPreview)
     *
     * @param array<string, mixed> $params
     */
    public function createPreview(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/preview',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get SAT history sync progress
     *
     * GET /v2/invoices/download/progress (getInvoicesDownloadProgress)
     *
     * @param array<string, mixed> $query
     */
    public function getProgress(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/download/progress',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Register business with SAT (manual)
     *
     * POST /v2/invoices/download/register (createInvoicesDownloadRegister)
     *
     * @param array<string, mixed> $params
     */
    public function register(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/register',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Create bulk download request
     *
     * POST /v2/invoices/download/request (createInvoicesDownloadRequest)
     *
     * @param array<string, mixed> $params
     */
    public function createRequest(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/download/request',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get schedule configuration
     *
     * GET /v2/invoices/download/schedule (getInvoicesDownloadSchedule)
     *
     * @param array<string, mixed> $query
     */
    public function getSchedule(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/download/schedule',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Save schedule configuration
     *
     * PUT /v2/invoices/download/schedule (updateInvoicesDownloadSchedule)
     *
     * @param array<string, mixed> $params
     */
    public function updateSchedule(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: '/invoices/download/schedule',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get download request history
     *
     * GET /v2/invoices/download/schedule/history (getInvoicesDownloadScheduleHistory)
     *
     * @param array<string, mixed> $query
     */
    public function getScheduleHistory(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/download/schedule/history',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Check download request status
     *
     * GET /v2/invoices/download/status/{request_id} (getInvoicesDownloadStatusByRequestId)
     *
     * @param array<string, mixed> $query
     */
    public function getRequestStatus(string $requestId, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/download/status/{request_id}', ['request_id' => $requestId]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update bulk-download sync period
     *
     * PUT /v2/invoices/download/sync-period (updateBulkDownloadSyncPeriod)
     *
     * @param array<string, mixed> $params
     */
    public function updateSyncPeriod(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: '/invoices/download/sync-period',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Import CFDI XMLs the team already holds
     *
     * POST /v2/invoices/import (importInvoiceXml)
     *
     * @param array<string, mixed> $params
     */
    public function importXml(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/import',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List SAT invoices
     *
     * GET /v2/invoices/sat (listSatInvoices)
     *
     * @param array<string, mixed> $query
     */
    public function listSatInvoices(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/sat',
            paginationStyle: AutoPaginator::STYLE_STARTING_AFTER,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listSatInvoices().
     *
     * GET /v2/invoices/sat (listSatInvoices)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listSatInvoicesAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/sat',
            paginationStyle: AutoPaginator::STYLE_STARTING_AFTER,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Get a SAT invoice
     *
     * GET /v2/invoices/sat/{uuid} (getSatInvoice)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveSatInvoice(string $uuid, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/sat/{uuid}', ['uuid' => $uuid]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Generate PDF for a received SAT invoice
     *
     * POST /v2/invoices/sat/{uuid}/pdf (generateSatPdf)
     *
     * @param array<string, mixed> $params
     */
    public function generateSatPdf(string $uuid, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/sat/{uuid}/pdf', ['uuid' => $uuid]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Retry XML download
     *
     * POST /v2/invoices/sat/{uuid}/retry-xml (retrySatXmlDownload)
     *
     * @param array<string, mixed> $params
     */
    public function retrySatXml(string $uuid, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/sat/{uuid}/retry-xml', ['uuid' => $uuid]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
    /**
     * Download a SAT bulk-download package ZIP as raw binary bytes.
     */
    public function downloadPackageZip(string $packageId, ?RequestOptions $options = null): BinaryFile
    {
        $payload = $this->retrievePackage($packageId, [], $options);
        return $this->extractBase64File($payload, $packageId . '.zip', 'application/zip', 'zip');
    }

    /**
     * Generate and download a SAT CFDI PDF as raw binary bytes (decodes raw { "pdf": "<base64>" } response).
     */
    public function downloadSatPdf(string $uuid, ?RequestOptions $options = null): BinaryFile
    {
        $payload = $this->generateSatPdf($uuid, [], $options);
        if (is_array($payload) && isset($payload['pdf']) && is_string($payload['pdf'])) {
            return BinaryFile::fromBase64($payload['pdf'], $uuid . '.pdf', 'application/pdf');
        }
        return $this->extractBase64File($payload, $uuid . '.pdf', 'application/pdf', 'pdf');
    }

}
