/**
 * OAuth 2.0 resource (7 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource } from "./base.js";
import type { OAuth2TokenResponse } from "../types/index.js";

export class OAuth2Resource extends Resource {
  /**
   * Initiate OAuth 2.0 PKCE authorization consent flow
   *
   * `GET /v2/oauth2/authorize` (`oauth2Authorize`)
   */
  async authorize(params?: QueryParams, options?: RequestOptions): Promise<string> {
    return this.transport.request<string>({
      method: "GET",
      path: "/oauth2/authorize",
      query: params as QueryParams | undefined,
      auth: "oauth2_public",
      unwrapMode: "raw",
      responseType: "text",
      options,
    });
  }

  /**
   * Rotate refresh token via query params (legacy; prefer POST)
   *
   * `GET /v2/oauth2/refresh` (`oauth2Refresh`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async refreshLegacy(params?: QueryParams, options?: RequestOptions): Promise<OAuth2TokenResponse> {
    return this.transport.request<OAuth2TokenResponse>({
      method: "GET",
      path: "/oauth2/refresh",
      query: params as QueryParams | undefined,
      auth: "oauth2_public",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Rotate refresh token and obtain fresh live/test access tokens
   *
   * `POST /v2/oauth2/refresh` (`oauth2RefreshPost`)
   */
  async refresh(params: Record<string, unknown>, options?: RequestOptions): Promise<OAuth2TokenResponse> {
    return this.transport.request<OAuth2TokenResponse>({
      method: "POST",
      path: "/oauth2/refresh",
      body: params,
      contentType: "application/x-www-form-urlencoded",
      auth: "oauth2_public",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Revoke an OAuth token via query params (legacy; prefer POST)
   *
   * `GET /v2/oauth2/revoke` (`oauth2Revoke`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async revokeLegacy(params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/oauth2/revoke",
      query: params as QueryParams | undefined,
      auth: "oauth2_public",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Revoke an OAuth access or refresh token (and its paired token)
   *
   * `POST /v2/oauth2/revoke` (`oauth2RevokePost`)
   */
  async revoke(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/oauth2/revoke",
      body: params,
      contentType: "application/x-www-form-urlencoded",
      auth: "oauth2_public",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Exchange authorization code via query params (legacy; prefer POST)
   *
   * `GET /v2/oauth2/token` (`oauth2Token`)
   * @deprecated This endpoint is marked deprecated in gigstack API v2.
   */
  async tokenLegacy(params?: QueryParams, options?: RequestOptions): Promise<OAuth2TokenResponse> {
    return this.transport.request<OAuth2TokenResponse>({
      method: "GET",
      path: "/oauth2/token",
      query: params as QueryParams | undefined,
      auth: "oauth2_public",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Exchange authorization code + PKCE verifier for live/test access tokens and refresh token
   *
   * `POST /v2/oauth2/token` (`oauth2TokenPost`)
   */
  async token(params: Record<string, unknown>, options?: RequestOptions): Promise<OAuth2TokenResponse> {
    return this.transport.request<OAuth2TokenResponse>({
      method: "POST",
      path: "/oauth2/token",
      body: params,
      contentType: "application/x-www-form-urlencoded",
      auth: "oauth2_public",
      unwrapMode: "raw",
      options,
    });
  }

}
