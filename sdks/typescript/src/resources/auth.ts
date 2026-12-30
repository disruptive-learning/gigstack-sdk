/**
 * Auth resource (4 operations).
 */

import type { RequestOptions } from "../http.js";
import { Resource } from "./base.js";
import type { HealthResponse } from "../types/index.js";

export class AuthResource extends Resource {
  /**
   * Health check
   *
   * `GET /v2/auth/health` (`authHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/auth/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /**
   * Exchange an approved browser request for a test-only account
   *
   * `POST /v2/auth/sandbox` (`createAgentSandbox`)
   */
  async createSandbox(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/auth/sandbox",
      body: params,
      contentType: "application/json",
      auth: "none",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Claim a sandbox with the emailed code
   *
   * `POST /v2/auth/sandbox/claim` (`claimAgentSandbox`)
   */
  async claimSandbox(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/auth/sandbox/claim",
      body: params,
      contentType: "application/json",
      auth: "none",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Browser verification for new agent accounts
   *
   * `POST /v2/auth/sandbox/verify` (`verifyAgentSandbox`)
   */
  async verifySandbox(params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/auth/sandbox/verify",
      body: params,
      contentType: "application/json",
      auth: "none",
      unwrapMode: "data",
      options,
    });
  }

}
