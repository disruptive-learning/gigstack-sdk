/**
 * Webhooks resource (13 operations).
 */

import type { RequestOptions, QueryParams } from "../http.js";
import { Resource, splitQueryAndBody } from "./base.js";
import { createAutoPaginator, type AutoPaginator, type Page } from "../pagination.js";
import { constructEvent, verifyLegacySignature, verifySignature, verifyStandardSignature, type VerifyWebhookOptions, type WebhookEvent, type WebhookHeaders } from "../webhooks.js";
import type { CursorListParams, HealthResponse, Webhook, WebhookCreateParams } from "../types/index.js";

export class WebhooksResource extends Resource {
  /**
   * List webhook delivery logs
   *
   * `GET /v2/teams/{id}/webhook-deliveries` (`listWebhookDeliveryLogs`)
   */
  async listDeliveryLogs(id: string, params?: CursorListParams, options?: RequestOptions): Promise<Page<Record<string, unknown>>> {
    return this.transport.request<Page<Record<string, unknown>>>({
      method: "GET",
      path: "/teams/{id}/webhook-deliveries",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `listDeliveryLogs` (`cursor` pagination).
   */
  listDeliveryLogsAutoPaging(id: string, params?: CursorListParams, options?: RequestOptions): AutoPaginator<Record<string, unknown>> {
    return createAutoPaginator<Record<string, unknown>, CursorListParams>("cursor", params, (nextParams) =>
      this.listDeliveryLogs(id, nextParams, options),
    );
  }

  /**
   * Read one webhook delivery log
   *
   * `GET /v2/teams/{id}/webhook-deliveries/{logId}` (`getWebhookDeliveryLog`)
   */
  async retrieveDeliveryLog(id: string, logId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/webhook-deliveries/{logId}",
      pathParams: { id, logId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Retry a stored webhook event
   *
   * `POST /v2/teams/{id}/webhook-deliveries/{logId}/retry` (`retryWebhookDelivery`)
   */
  async retryDelivery(id: string, logId: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/teams/{id}/webhook-deliveries/{logId}/retry",
      pathParams: { id, logId },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read a webhook operation
   *
   * `GET /v2/teams/{id}/webhook-operations/{operationId}` (`getManualWebhookOperation`)
   */
  async retrieveManualOperation(id: string, operationId: string, params?: QueryParams, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/teams/{id}/webhook-operations/{operationId}",
      pathParams: { id, operationId },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * List webhooks
   *
   * `GET /v2/webhooks` (`listWebhooks`)
   */
  async list(params?: CursorListParams, options?: RequestOptions): Promise<Page<Webhook>> {
    return this.transport.request<Page<Webhook>>({
      method: "GET",
      path: "/webhooks",
      query: params as QueryParams | undefined,
      unwrapMode: "page",
      paginationStyle: "cursor",
      options,
    });
  }

  /**
   * Auto-paginate through all items from `list` (`cursor` pagination).
   */
  listAutoPaging(params?: CursorListParams, options?: RequestOptions): AutoPaginator<Webhook> {
    return createAutoPaginator<Webhook, CursorListParams>("cursor", params, (nextParams) =>
      this.list(nextParams, options),
    );
  }

  /**
   * Create webhook
   *
   * `POST /v2/webhooks` (`createWebhooks`)
   */
  async create(params: WebhookCreateParams, options?: RequestOptions): Promise<Webhook> {
    return this.transport.request<Webhook>({
      method: "POST",
      path: "/webhooks",
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Delete webhook
   *
   * `DELETE /v2/webhooks/{id}` (`deleteWebhooksById`)
   */
  async delete(id: string, params?: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "DELETE",
      path: "/webhooks/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Get webhook
   *
   * `GET /v2/webhooks/{id}` (`getWebhooksById`)
   */
  async retrieve(id: string, params?: QueryParams, options?: RequestOptions): Promise<Webhook> {
    return this.transport.request<Webhook>({
      method: "GET",
      path: "/webhooks/{id}",
      pathParams: { id },
      query: params as QueryParams | undefined,
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Update webhook
   *
   * `PUT /v2/webhooks/{id}` (`updateWebhooksById`)
   */
  async update(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Webhook> {
    return this.transport.request<Webhook>({
      method: "PUT",
      path: "/webhooks/{id}",
      pathParams: { id },
      body: params,
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Send current resource state
   *
   * `POST /v2/webhooks/{id}/resend-current` (`resendCurrentWebhook`)
   */
  async resendCurrent(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["team"], ["operation_id","expected_livemode","confirmed","event","resource_id","source_team_id","log_id","acknowledge_duplicate_delivery"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/webhooks/{id}/resend-current",
      pathParams: { id },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Send a test event
   *
   * `POST /v2/webhooks/{id}/test` (`testManualWebhook`)
   */
  async test(id: string, params: Record<string, unknown>, options?: RequestOptions): Promise<Record<string, unknown>> {
    const { query, body } = splitQueryAndBody(params as Record<string, unknown> | undefined, ["team"], ["operation_id","expected_livemode","confirmed","event","resource_id","source_team_id"]);
    return this.transport.request<Record<string, unknown>>({
      method: "POST",
      path: "/webhooks/{id}/test",
      pathParams: { id },
      query,
      body: body ?? {},
      contentType: "application/json",
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Read webhook configuration operation
   *
   * `GET /v2/webhooks/configuration-operations/{operationId}` (`getWebhookConfigurationOperation`)
   */
  async retrieveConfigurationOperation(operationId: string, options?: RequestOptions): Promise<Record<string, unknown>> {
    return this.transport.request<Record<string, unknown>>({
      method: "GET",
      path: "/webhooks/configuration-operations/{operationId}",
      pathParams: { operationId },
      unwrapMode: "data",
      options,
    });
  }

  /**
   * Health check
   *
   * `GET /v2/webhooks/health` (`webhooksHealth`)
   */
  async health(options?: RequestOptions): Promise<HealthResponse> {
    return this.transport.request<HealthResponse>({
      method: "GET",
      path: "/webhooks/health",
      auth: "none",
      unwrapMode: "raw",
      options,
    });
  }

  /** Verify a webhook signature (auto-detecting Scheme A and Scheme B). */
  verifySignature(payload: string | Uint8Array, headers: WebhookHeaders, secret: string, options?: VerifyWebhookOptions): true {
    return verifySignature(payload, headers, secret, options);
  }

  /** Verify a Scheme A (standard Svix-style) webhook signature. */
  verifyStandardSignature(payload: string | Uint8Array, headers: WebhookHeaders, secret: string, options?: VerifyWebhookOptions): true {
    return verifyStandardSignature(payload, headers, secret, options);
  }

  /** Verify a Scheme B (legacy `X-Gigstack-Signature`) webhook signature. */
  verifyLegacySignature(payload: string | Uint8Array, headers: WebhookHeaders, secret: string): true {
    return verifyLegacySignature(payload, headers, secret);
  }

  /** Verify the webhook signature and parse the raw payload as a typed JSON event. */
  constructEvent<T extends WebhookEvent = WebhookEvent>(payload: string | Uint8Array, headers: WebhookHeaders, secret: string, options?: VerifyWebhookOptions): T {
    return constructEvent<T>(payload, headers, secret, options);
  }

}
