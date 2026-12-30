/**
 * SAT bulk download resource (30 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { type FileUpload, type BinaryFile, extractBinaryFile } from "../files.js";
import type { SatInvoice, StartingAfterListParams } from "../types/index.js";

export class SatBulkDownloadResource extends Resource {
  /**
   * Activate Descarga Masiva SAT
   *
   * `POST /v2/invoices/download/activate` (`createInvoicesDownloadActivate`)
   */
  async activate(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/activate",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Check activation status
   *
   * `GET /v2/invoices/download/activate/status` (`getInvoicesDownloadActivateStatus`)
   */
  async getActivationStatus(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/activate/status",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect the CIEC
   *
   * `DELETE /v2/invoices/download/ciec` (`deleteInvoicesDownloadCiec`)
   */
  async deleteCiec(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/invoices/download/ciec",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get the CIEC connection status
   *
   * `GET /v2/invoices/download/ciec` (`getInvoicesDownloadCiec`)
   */
  async getCiec(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/ciec",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Connect with the SAT password (CIEC)
   *
   * `POST /v2/invoices/download/ciec` (`createInvoicesDownloadCiec`)
   */
  async connectCiec(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/ciec",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Deactivate Descarga Masiva SAT
   *
   * `POST /v2/invoices/download/deactivate` (`createInvoicesDownloadDeactivate`)
   */
  async deactivate(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/deactivate",
      body: params,
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Debug registration status
   *
   * `GET /v2/invoices/download/debug` (`getInvoicesDownloadDebug`)
   */
  async getDebug(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/debug",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Enable SAT sync
   *
   * `POST /v2/invoices/download/enable-sync` (`createInvoicesDownloadEnableSync`)
   */
  async enableSync(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/enable-sync",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upload FIEL credentials
   *
   * `POST /v2/invoices/download/fiel` (`createInvoicesDownloadFiel`)
   */
  async uploadFiel(params: { cert: FileUpload | Blob | Uint8Array; key: FileUpload | Blob | Uint8Array; password: string; sync_period?: string; phone?: string; [key: string]: unknown }, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/fiel",
      body: params,
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Download XMLs for chosen CFDIs
   *
   * `POST /v2/invoices/download/import` (`importInvoicesDownload`)
   */
  async importInvoices(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/import",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get single invoice from SAT
   *
   * `GET /v2/invoices/download/invoice/{uuid}` (`getInvoicesDownloadInvoiceByUuid`)
   */
  async retrieveDownloadedInvoice(uuid: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/invoice/{uuid}",
      pathParams: { uuid },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List recent preview and import jobs
   *
   * `GET /v2/invoices/download/jobs` (`listInvoicesDownloadJobs`)
   */
  async listJobs(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/jobs",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get one job with per-window detail
   *
   * `GET /v2/invoices/download/jobs/{id}` (`getInvoicesDownloadJob`)
   */
  async retrieveJob(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/jobs/{id}",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Stop a running job
   *
   * `POST /v2/invoices/download/jobs/{id}/cancel` (`cancelInvoicesDownloadJob`)
   */
  async cancelJob(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/jobs/{id}/cancel",
      pathParams: { id },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Download XML package
   *
   * `GET /v2/invoices/download/package/{package_id}` (`getInvoicesDownloadPackageByPackageId`)
   */
  async retrievePackage(package_id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/package/{package_id}",
      pathParams: { package_id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Connect FIEL credentials from a PFX file
   *
   * `POST /v2/invoices/download/pfx` (`connectFielPfx`)
   */
  async connectFielPfx(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/pfx",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Preview a range of SAT history before paying for it
   *
   * `POST /v2/invoices/download/preview` (`createInvoicesDownloadPreview`)
   */
  async createPreview(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/preview",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get SAT history sync progress
   *
   * `GET /v2/invoices/download/progress` (`getInvoicesDownloadProgress`)
   */
  async getProgress(params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/progress",
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Register business with SAT (manual)
   *
   * `POST /v2/invoices/download/register` (`createInvoicesDownloadRegister`)
   */
  async register(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/register",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Create bulk download request
   *
   * `POST /v2/invoices/download/request` (`createInvoicesDownloadRequest`)
   */
  async createRequest(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/download/request",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get schedule configuration
   *
   * `GET /v2/invoices/download/schedule` (`getInvoicesDownloadSchedule`)
   */
  async getSchedule(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/schedule",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Save schedule configuration
   *
   * `PUT /v2/invoices/download/schedule` (`updateInvoicesDownloadSchedule`)
   */
  async updateSchedule(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/invoices/download/schedule",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get download request history
   *
   * `GET /v2/invoices/download/schedule/history` (`getInvoicesDownloadScheduleHistory`)
   */
  async getScheduleHistory(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/schedule/history",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Check download request status
   *
   * `GET /v2/invoices/download/status/{request_id}` (`getInvoicesDownloadStatusByRequestId`)
   */
  async getRequestStatus(request_id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/invoices/download/status/{request_id}",
      pathParams: { request_id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update bulk-download sync period
   *
   * `PUT /v2/invoices/download/sync-period` (`updateBulkDownloadSyncPeriod`)
   */
  async updateSyncPeriod(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/invoices/download/sync-period",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Import CFDI XMLs the team already holds
   *
   * `POST /v2/invoices/import` (`importInvoiceXml`)
   */
  async importXml(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/import",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List SAT invoices
   *
   * `GET /v2/invoices/sat` (`listSatInvoices`)
   */
  async listSatInvoices(params?: StartingAfterListParams, options?: RequestOptions): Promise<Page<SatInvoice>> {
    return this.transport.request<Page<SatInvoice>>({
      method: "GET",
      path: "/invoices/sat",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "starting_after",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listSatInvoices` (`starting_after` pagination).
   */
  listSatInvoicesAutoPaging(params?: StartingAfterListParams, options?: RequestOptions): AutoPaginator<SatInvoice> {
    return createAutoPaginator<SatInvoice, StartingAfterListParams>("starting_after", params, (nextParams) =>
      this.listSatInvoices(nextParams, options),
    );
  }

  /**
   * Get a SAT invoice
   *
   * `GET /v2/invoices/sat/{uuid}` (`getSatInvoice`)
   */
  async retrieveSatInvoice(uuid: string, options?: RequestOptions): Promise<SatInvoice> {
    return this.transport.request<SatInvoice>({
      method: "GET",
      path: "/invoices/sat/{uuid}",
      pathParams: { uuid },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Generate PDF for a received SAT invoice
   *
   * `POST /v2/invoices/sat/{uuid}/pdf` (`generateSatPdf`)
   */
  async generateSatPdf(uuid: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/sat/{uuid}/pdf",
      pathParams: { uuid },
      body: params,
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Retry XML download
   *
   * `POST /v2/invoices/sat/{uuid}/retry-xml` (`retrySatXmlDownload`)
   */
  async retrySatXml(uuid: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/invoices/sat/{uuid}/retry-xml",
      pathParams: { uuid },
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Download a SAT bulk download package ZIP as raw decoded bytes.
   */
  async downloadPackageZip(packageId: string, options?: RequestOptions): Promise<BinaryFile> {
    const res = await this.retrievePackage(packageId, options);
    return extractBinaryFile(res, `${packageId}.zip`, "application/zip", "zip");
  }

  /**
   * Generate and download a PDF representation of a downloaded SAT invoice as raw decoded bytes.
   */
  async downloadSatPdf(uuid: string, options?: RequestOptions): Promise<BinaryFile> {
    const res = await this.generateSatPdf(uuid, undefined, options);
    return extractBinaryFile(res, `${uuid}.pdf`, "application/pdf", "pdf");
  }

}
