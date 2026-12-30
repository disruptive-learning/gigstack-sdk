/**
 * Shared request/response domain types for the gigstack API v2.
 */

export type Metadata = Record<string, string | number | boolean | null>;

export interface ListDateFilter {
  "created[gte]"?: number | string;
  "created[gt]"?: number | string;
  "created[lte]"?: number | string;
  "created[lt]"?: number | string;
}

export interface NextListParams extends ListDateFilter {
  limit?: number;
  next?: string;
  page?: number;
  order_by?: string;
  sort?: "asc" | "desc";
  team?: string;
  [key: string]: unknown;
}

export interface CursorListParams {
  limit?: number;
  cursor?: string;
  team?: string;
  [key: string]: unknown;
}

export interface PageSearchParams {
  q?: string;
  limit?: number;
  page?: number;
  team?: string;
  [key: string]: unknown;
}

export interface StartingAfterListParams {
  limit?: number;
  starting_after?: string;
  team?: string;
  [key: string]: unknown;
}

export interface HealthResponse {
  status: string;
  module: string;
  [key: string]: unknown;
}

export interface ClientAddress {
  country?: string;
  street?: string;
  zip?: string;
  city?: string;
  state?: string;
  exterior?: string;
  interior?: string;
  municipality?: string;
  neighborhood?: string;
}

export interface Client {
  id: string;
  name?: string;
  legal_name?: string;
  company?: string;
  email: string;
  phone?: string;
  bcc?: string[];
  tax_id?: string;
  tax_system?: string;
  use?: string;
  address?: ClientAddress;
  metadata?: Metadata;
  is_valid?: boolean;
  from: string;
  livemode: boolean;
  owner: string;
  team: string;
  created_at: number;
  efos?: Record<string, unknown>;
  fiscal_validation?: Record<string, unknown>;
  warnings?: unknown[];
  sat_status?: Record<string, unknown>;
  defaults?: Record<string, unknown>;
  [key: string]: unknown;
}

export interface ClientCreateParams {
  name: string;
  legal_name?: string;
  company?: string;
  email?: string;
  phone?: string;
  bcc?: string[];
  tax_id?: string;
  tax_system?: string;
  use?: string;
  address?: ClientAddress;
  metadata?: Metadata;
  search?: Record<string, unknown>;
  defaults?: Record<string, unknown>;
  check_pending_receipts?: boolean;
  [key: string]: unknown;
}

export interface ClientUpdateParams extends Partial<ClientCreateParams> {
  [key: string]: unknown;
}

export interface InvoiceTax {
  type?: string;
  rate?: number;
  factor?: string;
  withholding?: boolean;
  base?: number;
  [key: string]: unknown;
}

export interface InvoiceItemInput {
  id?: string;
  quantity: number;
  description?: string;
  sku?: string;
  product_key?: string;
  unit_key?: string;
  unit_name?: string;
  unit_price?: number;
  discount?: number;
  taxability?: string;
  taxes?: InvoiceTax[];
  third_party?: Record<string, unknown>;
  item_complement?: Record<string, unknown>;
  note?: string;
  [key: string]: unknown;
}

export interface Invoice {
  id?: string;
  uuid?: string;
  client?: Client;
  created_at?: number;
  currency?: string;
  exchange_rate?: number;
  total?: number;
  subtotal?: number;
  taxes?: number;
  discount?: number;
  withholding_taxes?: number;
  series?: string;
  folio_number?: number;
  invoice_type?: string;
  document_kind?: string;
  use?: string;
  payment_form?: string;
  payment_method?: string;
  status?: string;
  livemode?: boolean;
  owner?: string;
  from?: string;
  items?: Record<string, unknown>[];
  stamp?: Record<string, unknown>;
  cancellation?: Record<string, unknown>;
  verification_url?: string;
  files?: Record<string, unknown>;
  idempotency_key?: string;
  team?: string;
  metadata?: Metadata;
  [key: string]: unknown;
}

export interface InvoiceIncomeCreateParams {
  client: string | Record<string, unknown>;
  currency: string;
  use: string;
  items: InvoiceItemInput[];
  payment_form: string;
  payment_method: string;
  exchange_rate?: number;
  series?: string;
  folio_number?: number;
  idempotency_key?: string;
  return_files?: boolean;
  send_email?: boolean;
  ignore_emails?: boolean;
  emails?: string[];
  exports?: string;
  related_documents?: Record<string, unknown>[];
  global?: Record<string, unknown>;
  invoice_pdf_notes?: string;
  metadata?: Metadata;
  [key: string]: unknown;
}

export interface InvoiceDownloadUrls {
  pdf?: string;
  xml?: string;
  expires_at?: number | string;
  files?: Array<{ type?: string; url?: string; filename?: string; expires_at?: number | string }>;
  [key: string]: unknown;
}

export interface Payment {
  id: string;
  client?: Client;
  emails?: string[];
  currency: string;
  exchange_rate: number;
  items: Record<string, unknown>[];
  metadata?: Metadata;
  team: string;
  idempotency_key?: string;
  from: string;
  invoices?: unknown[];
  livemode: boolean;
  owner: string;
  payment_form?: string;
  payments?: unknown[];
  receipts?: unknown[];
  refunds?: unknown[];
  short_url?: string;
  success_url?: string;
  status: string;
  total: number;
  total_refunded?: number;
  subtotal: number;
  taxes: number;
  discount?: number;
  withholding_taxes?: number;
  created_at: number;
  succeeded_at?: number;
  payment_processor?: string;
  [key: string]: unknown;
}

export interface Receipt {
  id: string;
  client?: Client;
  currency?: string;
  exchange_rate?: number;
  items?: Record<string, unknown>[];
  status?: string;
  total?: number;
  subtotal?: number;
  taxes?: number;
  livemode?: boolean;
  team?: string;
  idempotency_key?: string;
  metadata?: Metadata;
  created_at?: number;
  [key: string]: unknown;
}

export interface Service {
  id?: string;
  description?: string;
  sku?: string;
  product_key?: string;
  unit_key?: string;
  unit_name?: string;
  unit_price?: number;
  taxes?: InvoiceTax[];
  quantity?: number;
  discount?: number;
  team: string;
  from?: string;
  created_at: number;
  metadata?: Metadata;
  [key: string]: unknown;
}

export interface ServiceCreateParams {
  description: string;
  product_key: string;
  unit_key: string;
  unit_price: number;
  unit_name?: string;
  sku?: string;
  taxes?: InvoiceTax[];
  taxability?: string;
  metadata?: Metadata;
  [key: string]: unknown;
}

export interface Team {
  id: string;
  legal_name?: string;
  tax_id?: string;
  tax_system?: string;
  support_email?: string;
  support_phone?: string;
  address?: ClientAddress;
  brand?: Record<string, unknown>;
  metadata?: Metadata;
  deactivated?: boolean;
  deactivated_at?: number;
  [key: string]: unknown;
}

export type WebhookEventType =
  | "payment.created"
  | "payment.updated"
  | "payment.succeeded"
  | "payment.canceled"
  | "payment.deleted"
  | "payment.upcoming_due_date"
  | "invoice.created"
  | "invoice.canceled"
  | "invoice.failed"
  | "invoice_batch.completed"
  | "payment_batch.completed"
  | "receipt.created"
  | "receipt.updated"
  | "receipt.completed"
  | "receipt.deleted"
  | "customer.created"
  | "customer.updated"
  | "customer.deleted"
  | "service.created"
  | "service.updated"
  | "service.deleted"
  | "sat.invoice.synced"
  | "teams.created"
  | "teams.sat.completed"
  | "teams.stripe.completed"
  | "teams.openpay.completed"
  | "teams.sat.manifest.signed";

export interface Webhook {
  id: string;
  url: string;
  events: WebhookEventType[] | string[];
  status: string;
  description?: string;
  owner: string;
  created_at: number;
  version: string;
  mode: "all" | "live" | "test" | string;
  type: string;
  revision: string;
  effect_scope?: string;
  security?: Record<string, unknown>;
  signing?: Record<string, unknown>;
  [key: string]: unknown;
}

export interface WebhookCreateParams {
  url: string;
  events: Array<WebhookEventType | string>;
  operation_id?: string;
  description?: string;
  status?: string;
  version?: "v2" | "v1" | "v1.1" | string;
  mode?: "all" | "live" | "test" | string;
  type?: string;
  security?: Record<string, unknown>;
  signing?: Record<string, unknown>;
  [key: string]: unknown;
}

export interface Retention {
  id?: string;
  uuid?: string;
  status?: string;
  livemode?: boolean;
  team?: string;
  total?: number;
  created_at?: number;
  [key: string]: unknown;
}

export interface PayrollReceipt {
  id: string;
  object: string;
  livemode: boolean;
  status: string;
  uuid?: string;
  series: string;
  folio?: string;
  stamped_at?: string;
  cfdi_date?: string;
  tipo_nomina?: string;
  period: Record<string, unknown>;
  days_paid?: number;
  employee: Record<string, unknown>;
  totals: Record<string, unknown>;
  lines?: Record<string, unknown>;
  calc?: Record<string, unknown>;
  warnings?: unknown[];
  error?: Record<string, unknown>;
  files: Record<string, unknown>;
  pdf_available?: boolean;
  replayed?: boolean;
  created?: number;
  updated?: number;
  [key: string]: unknown;
}

export interface SatProductKey {
  code: string;
  description: string;
  similar?: string;
  type?: string;
  division?: string;
  group?: string;
  [key: string]: unknown;
}

export interface SatUnitKey {
  code: string;
  name: string;
  [key: string]: unknown;
}

export interface SatInvoice {
  id?: string;
  uuid?: string;
  direction?: string;
  issuer?: Record<string, unknown>;
  receiver?: Record<string, unknown>;
  invoice_type?: string;
  series?: string;
  folio?: string;
  subtotal?: number;
  total?: number;
  currency?: string;
  exchange_rate?: number;
  issue_date?: string;
  stamp_date?: string;
  cancellation_date?: string;
  status?: string;
  pac_rfc?: string;
  version?: string;
  has_xml?: boolean;
  created_at?: number;
  updated_at?: number;
  [key: string]: unknown;
}

export interface DocumentRecord {
  id?: string;
  document_type?: string;
  name?: string;
  description?: string;
  file_url?: string;
  file_name?: string;
  file_size?: number;
  mime_type?: string;
  linked_entities?: unknown[];
  compliance_status?: string;
  tags?: string[];
  metadata?: Metadata;
  created_at?: number;
  updated_at?: number;
  livemode?: boolean;
  [key: string]: unknown;
}

export interface User {
  id?: string;
  email?: string;
  first_name?: string;
  last_name?: string;
  phone?: string;
  teams?: unknown[];
  created_at?: number;
  company_role?: string;
  address?: ClientAddress;
  [key: string]: unknown;
}

export interface PlatformPayoutRun {
  id: string;
  status: string;
  result?: string;
  livemode: boolean;
  team: string;
  created_at: number;
  months?: string[];
  total_movements?: number;
  included_count?: number;
  excluded_count?: number;
  planned_documents?: Record<string, unknown>;
  progress?: Record<string, unknown>;
  error?: string;
  [key: string]: unknown;
}

export interface Journey {
  id: string;
  name: string;
  description?: string;
  livemode: boolean;
  owner: string;
  team: string;
  created_at: number;
  last_updated?: number;
  status: string;
  version?: number;
  triggerType?: string;
  graph?: Record<string, unknown>;
  groupId?: string;
  [key: string]: unknown;
}

export interface JourneyGroup {
  id: string;
  name: string;
  description?: string;
  livemode: boolean;
  owner: string;
  team: string;
  created_at: number;
  last_updated?: number;
  [key: string]: unknown;
}

export interface OAuth2TokenResponse {
  access_token: string;
  access_token_test?: string;
  token_type: string;
  refresh_token?: string;
  expires_in?: number;
  [key: string]: unknown;
}
