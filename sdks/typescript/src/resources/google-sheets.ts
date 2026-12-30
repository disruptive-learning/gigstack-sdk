/**
 * Google Sheets resource (12 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";

export class GoogleSheetsResource extends Resource {
  /**
   * Disconnect Google Sheets (deprecated DELETE)
   *
   * `DELETE /v2/sheets` (`disconnectSheets`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async disconnectLegacy(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/sheets",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get Google Sheets connection status
   *
   * `GET /v2/sheets` (`getSheetsConnection`)
   */
  async getConnection(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/sheets",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Connect a Google spreadsheet
   *
   * `POST /v2/sheets/connect` (`connectSheets`)
   */
  async connect(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/sheets/connect",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Disconnect Google Sheets
   *
   * `POST /v2/sheets/disconnect` (`disconnectGoogleSheets`)
   */
  async disconnect(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/sheets/disconnect",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Enable Google Sheets imports
   *
   * `POST /v2/sheets/enable` (`enableSheets`)
   */
  async enable(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/sheets/enable",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List mappable Google Sheets fields
   *
   * `GET /v2/sheets/fields` (`getSheetsFields`)
   */
  async getFields(params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/sheets/fields",
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Refresh Google Sheets headers
   *
   * `GET /v2/sheets/headers` (`refreshSheetsHeaders`)
   */
  async refreshHeaders(options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/sheets/headers",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Save a Google Sheets import mapping
   *
   * `PUT /v2/sheets/mapping` (`updateSheetsMapping`)
   */
  async updateMapping(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/sheets/mapping",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Pause Google Sheets imports
   *
   * `POST /v2/sheets/pause` (`pauseSheets`)
   */
  async pause(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/sheets/pause",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Preview a Google Sheets import
   *
   * `POST /v2/sheets/preview` (`previewSheets`)
   */
  async preview(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/sheets/preview",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List the latest Google Sheets row outcomes
   *
   * `GET /v2/sheets/rows` (`listSheetsRows`)
   */
  async listRows(params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/sheets/rows",
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Queue a Google Sheets sync
   *
   * `POST /v2/sheets/sync` (`syncSheets`)
   */
  async sync(params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/sheets/sync",
      body: params,
      unwrapMode: "data",
      options,
    });
  }

}
