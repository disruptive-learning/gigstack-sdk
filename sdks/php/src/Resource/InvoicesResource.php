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
 * Invoices endpoints (35 operations).
 */
final class InvoicesResource extends AbstractResource
{
    /**
     * Cancel invoice (deprecated DELETE)
     *
     * DELETE /v2/invoices/{id} (cancelInvoice)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $params
     */
    public function cancelLegacy(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/invoices/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Get invoice
     *
     * GET /v2/invoices/{id} (getInvoiceById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieve(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Cancel invoice
     *
     * POST /v2/invoices/{id}/cancel (cancelInvoiceById)
     *
     * @param array<string, mixed> $params
     */
    public function cancel(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/{id}/cancel', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Ask the client to accept a pending cancellation
     *
     * POST /v2/invoices/{id}/cancellation/approval-request (createInvoicesByIdCancellationApprovalRequest)
     *
     * @param array<string, mixed> $params
     */
    public function requestCancellationApproval(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/{id}/cancellation/approval-request', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get invoice files
     *
     * GET /v2/invoices/{id}/files (getInvoicesByIdFiles)
     *
     * @param array<string, mixed> $query
     */
    public function getFiles(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/{id}/files', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Edit an invoice's PDF notes and fields (Colombia)
     *
     * PUT /v2/invoices/{id}/pdf-details (updateInvoicesByIdPdfDetails)
     *
     * @param array<string, mixed> $params
     */
    public function updatePdfDetails(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/invoices/{id}/pdf-details', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Resend invoice email
     *
     * POST /v2/invoices/{id}/send (createInvoicesByIdSend)
     *
     * @param array<string, mixed> $params
     */
    public function send(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/{id}/send', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List an invoice's support documents
     *
     * GET /v2/invoices/{id}/support-documents (getInvoicesByIdSupportDocuments)
     *
     * @param array<string, mixed> $query
     */
    public function listSupportDocuments(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/{id}/support-documents', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upload an invoice support document
     *
     * POST /v2/invoices/{id}/support-documents (createInvoicesByIdSupportDocuments)
     *
     * @param array<string, mixed> $params
     */
    public function uploadSupportDocument(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/{id}/support-documents', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List draft invoices
     *
     * GET /v2/invoices/draft (getInvoicesDraft)
     *
     * @param array<string, mixed> $query
     */
    public function listDrafts(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/draft',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listDrafts().
     *
     * GET /v2/invoices/draft (getInvoicesDraft)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listDraftsAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/draft',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create draft invoice (pre-factura)
     *
     * POST /v2/invoices/draft (createInvoicesDraft)
     *
     * @param array<string, mixed> $params
     */
    public function createDraft(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/draft',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Delete draft invoice
     *
     * DELETE /v2/invoices/draft/{id} (deleteInvoicesDraftById)
     *
     * @param array<string, mixed> $query
     */
    public function deleteDraft(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/invoices/draft/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get draft invoice
     *
     * GET /v2/invoices/draft/{id} (getInvoicesDraftById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveDraft(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/draft/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update draft invoice
     *
     * PUT /v2/invoices/draft/{id} (updateInvoicesDraftById)
     *
     * @param array<string, mixed> $params
     */
    public function updateDraft(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/invoices/draft/{id}', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Generate draft preview PDF (pre-factura)
     *
     * POST /v2/invoices/draft/{id}/preview (createInvoicesDraftByIdPreview)
     *
     * @param array<string, mixed> $params
     */
    public function previewDraft(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/draft/{id}/preview', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Stamp draft invoice (finalize)
     *
     * POST /v2/invoices/draft/{id}/stamp (createInvoicesDraftByIdStamp)
     *
     * @param array<string, mixed> $params
     */
    public function stampDraft(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/invoices/draft/{id}/stamp', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List egress invoices
     *
     * GET /v2/invoices/egress (getInvoicesEgress)
     *
     * @param array<string, mixed> $query
     */
    public function listEgress(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/egress',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listEgress().
     *
     * GET /v2/invoices/egress (getInvoicesEgress)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listEgressAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/egress',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create egress invoice
     *
     * POST /v2/invoices/egress (createInvoicesEgress)
     *
     * @param array<string, mixed> $params
     */
    public function createEgress(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/egress',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get egress invoice
     *
     * GET /v2/invoices/egress/{id} (getInvoicesEgressById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveEgress(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/egress/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Trigger end-of-month global invoicing
     *
     * POST /v2/invoices/eom/run (runEndOfMonthInvoicing)
     *
     * @param array<string, mixed> $params
     */
    public function runEndOfMonth(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/eom/run',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List CFDI errors
     *
     * GET /v2/invoices/errors (getInvoicesErrors)
     *
     * @param array<string, mixed> $query
     */
    public function listErrors(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/errors',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listErrors().
     *
     * GET /v2/invoices/errors (getInvoicesErrors)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listErrorsAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/errors',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Health check
     *
     * GET /v2/invoices/health (invoicesHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/invoices/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * List income invoices
     *
     * GET /v2/invoices/income (getInvoicesIncome)
     *
     * @param array<string, mixed> $query
     */
    public function listIncome(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/income',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listIncome().
     *
     * GET /v2/invoices/income (getInvoicesIncome)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listIncomeAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/income',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create income invoice
     *
     * POST /v2/invoices/income (createInvoicesIncome)
     *
     * @param array<string, mixed> $params
     */
    public function createIncome(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/income',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get income invoice
     *
     * GET /v2/invoices/income/{id} (getInvoicesIncomeById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveIncome(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/income/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Create a batch of income invoices
     *
     * POST /v2/invoices/income/batch (createIncomeInvoiceBatch)
     *
     * @param array<string, mixed> $params
     */
    public function createIncomeBatch(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/income/batch',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get an income invoice batch
     *
     * GET /v2/invoices/income/batch/{id} (getIncomeInvoiceBatch)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveIncomeBatch(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/income/batch/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * List the items of an income invoice batch
     *
     * GET /v2/invoices/income/batch/{id}/items (listIncomeInvoiceBatchItems)
     *
     * @param array<string, mixed> $query
     */
    public function listIncomeBatchItems(string $id, array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: $this->buildPath('/invoices/income/batch/{id}/items', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listIncomeBatchItems().
     *
     * GET /v2/invoices/income/batch/{id}/items (listIncomeInvoiceBatchItems)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listIncomeBatchItemsAutoPaging(string $id, array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: $this->buildPath('/invoices/income/batch/{id}/items', ['id' => $id]),
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * List payment complement invoices
     *
     * GET /v2/invoices/payment (getInvoicesPayment)
     *
     * @param array<string, mixed> $query
     */
    public function listPaymentComplements(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/payment',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listPaymentComplements().
     *
     * GET /v2/invoices/payment (getInvoicesPayment)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listPaymentComplementsAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/payment',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create payment complement (complemento de pago)
     *
     * POST /v2/invoices/payment (createInvoicesPayment)
     *
     * @param array<string, mixed> $params
     */
    public function createPaymentComplement(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/payment',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get payment complement invoice
     *
     * GET /v2/invoices/payment/{id} (getInvoicesPaymentById)
     *
     * @param array<string, mixed> $query
     */
    public function retrievePaymentComplement(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/payment/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Search invoices
     *
     * GET /v2/invoices/search (getInvoicesSearch)
     *
     * @param array<string, mixed> $query
     */
    public function search(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/search',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for search().
     *
     * GET /v2/invoices/search (getInvoicesSearch)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function searchAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/search',
            paginationStyle: AutoPaginator::STYLE_PAGE,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * List transfer invoices
     *
     * GET /v2/invoices/transfer (getInvoicesTransfer)
     *
     * @param array<string, mixed> $query
     */
    public function listTransfers(array $query = [], ?RequestOptions $options = null): Page
    {
        return $this->sendPageRequest(
            relativePath: '/invoices/transfer',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Auto-paginate through all items for listTransfers().
     *
     * GET /v2/invoices/transfer (getInvoicesTransfer)
     *
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    public function listTransfersAutoPaging(array $query = [], ?RequestOptions $options = null): Generator
    {
        return $this->sendAutoPaginate(
            relativePath: '/invoices/transfer',
            paginationStyle: AutoPaginator::STYLE_NEXT,
            query: $query,
            options: $options,
            auth: Transport::AUTH_BEARER,
        );
    }

    /**
     * Create transfer invoice (Carta Porte)
     *
     * POST /v2/invoices/transfer (postInvoicesTransfer)
     *
     * @param array<string, mixed> $params
     */
    public function createTransfer(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/invoices/transfer',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Get transfer invoice
     *
     * GET /v2/invoices/transfer/{id} (getInvoicesTransferById)
     *
     * @param array<string, mixed> $query
     */
    public function retrieveTransfer(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/invoices/transfer/{id}', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
    /**
     * Download the invoice PDF as raw binary bytes (decodes base64 from GET /invoices/{id}/files?file_type=pdf).
     */
    public function downloadPdf(string $id, ?RequestOptions $options = null): BinaryFile
    {
        $payload = $this->getFiles($id, ['file_type' => 'pdf'], $options);
        return $this->extractBase64File($payload, $id . '.pdf', 'application/pdf', 'pdf');
    }

    /**
     * Download the invoice CFDI XML as raw binary bytes (decodes base64 from GET /invoices/{id}/files?file_type=xml).
     */
    public function downloadXml(string $id, ?RequestOptions $options = null): BinaryFile
    {
        $payload = $this->getFiles($id, ['file_type' => 'xml'], $options);
        return $this->extractBase64File($payload, $id . '.xml', 'application/xml', 'xml');
    }

    /**
     * Request short-lived (5-minute) signed download URLs for invoice PDF and XML files.
     */
    public function getDownloadUrls(string $id, ?RequestOptions $options = null): mixed
    {
        return $this->getFiles($id, ['delivery' => 'download'], $options);
    }

}
