/**
 * Branding resource (7 operations).
 */

import type { RequestOptions } from "../http.js";
import { Resource } from "./base.js";
import { type FileUpload } from "../files.js";

export class BrandingResource extends Resource {
  /**
   * Read team branding
   *
   * `GET /v2/teams/{id}/brand` (`accountBrandGet`)
   */
  async get(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/brand",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update supplied team branding fields
   *
   * `PATCH /v2/teams/{id}/brand` (`accountBrandUpdate`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PATCH",
      path: "/teams/{id}/brand",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Analyze website brand voice without saving
   *
   * `POST /v2/teams/{id}/brand/analyze-voice` (`accountBrandAnalyzeVoice`)
   */
  async analyzeVoice(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/brand/analyze-voice",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Remove team logo
   *
   * `DELETE /v2/teams/{id}/brand/logo` (`accountBrandLogoDelete`)
   */
  async deleteLogo(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/teams/{id}/brand/logo",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Upload team logo
   *
   * `POST /v2/teams/{id}/brand/logo` (`accountBrandLogoUpload`)
   */
  async uploadLogo(id: string, params: { file: FileUpload | Blob | Uint8Array; [key: string]: unknown }, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/brand/logo",
      pathParams: { id },
      body: params,
      contentType: "multipart/form-data",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read customer portal registration
   *
   * `GET /v2/teams/{id}/customer-portal` (`accountPortalGet`)
   */
  async getCustomerPortal(id: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/customer-portal",
      pathParams: { id },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Register or rename customer portal
   *
   * `PUT /v2/teams/{id}/customer-portal` (`accountPortalSet`)
   */
  async setCustomerPortal(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "PUT",
      path: "/teams/{id}/customer-portal",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

}
