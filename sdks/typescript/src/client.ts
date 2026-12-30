/**
 * Main gigstack API v2 client wiring all 30 resource namespaces (378 operations).
 */

import {
  HttpTransport,
  type GigstackOptions,
  type RawRequestOptions,
  type RawResponse,
} from "./http.js";
import {
  APIKeysResource,
  AccountApprovalsResource,
  AuthResource,
  BillingResource,
  BrandingResource,
  ClientsResource,
  DocumentsResource,
  EmailDomainResource,
  FiscalHandoffResource,
  GoogleSheetsResource,
  IntegrationsResource,
  InvoicesResource,
  JourneyGroupsResource,
  JourneysResource,
  OAuth2Resource,
  PaymentsResource,
  PayrollResource,
  PlatformPayoutsResource,
  PricingResource,
  ProviderSetupResource,
  ReceiptsResource,
  RetentionsResource,
  SatBulkDownloadResource,
  SatCatalogsResource,
  SatListsResource,
  ServicesResource,
  TeamsResource,
  UsersResource,
  WebhooksResource,
  YourAccountResource,
} from "./resources/index.js";
import { webhooksHelper } from "./webhooks.js";

export class Gigstack {
  /** Static webhook signature verification helpers usable without an API client instance. */
  static readonly webhooks = webhooksHelper;

  private readonly transport: HttpTransport;

  readonly accountApprovals: AccountApprovalsResource;
  readonly apiKeys: APIKeysResource;
  readonly auth: AuthResource;
  readonly billing: BillingResource;
  readonly branding: BrandingResource;
  readonly clients: ClientsResource;
  readonly documents: DocumentsResource;
  readonly emailDomain: EmailDomainResource;
  readonly fiscalHandoff: FiscalHandoffResource;
  readonly googleSheets: GoogleSheetsResource;
  readonly integrations: IntegrationsResource;
  readonly invoices: InvoicesResource;
  readonly journeyGroups: JourneyGroupsResource;
  readonly journeys: JourneysResource;
  readonly oauth2: OAuth2Resource;
  readonly payments: PaymentsResource;
  readonly payroll: PayrollResource;
  readonly platformPayouts: PlatformPayoutsResource;
  readonly pricing: PricingResource;
  readonly providerSetup: ProviderSetupResource;
  readonly receipts: ReceiptsResource;
  readonly retentions: RetentionsResource;
  readonly satBulkDownload: SatBulkDownloadResource;
  readonly satCatalogs: SatCatalogsResource;
  readonly satLists: SatListsResource;
  readonly services: ServicesResource;
  readonly teams: TeamsResource;
  readonly users: UsersResource;
  readonly webhooks: WebhooksResource;
  readonly yourAccount: YourAccountResource;

  constructor(options: GigstackOptions = {}) {
    this.transport = new HttpTransport(options);

    this.accountApprovals = new AccountApprovalsResource(this.transport);
    this.apiKeys = new APIKeysResource(this.transport);
    this.auth = new AuthResource(this.transport);
    this.billing = new BillingResource(this.transport);
    this.branding = new BrandingResource(this.transport);
    this.clients = new ClientsResource(this.transport);
    this.documents = new DocumentsResource(this.transport);
    this.emailDomain = new EmailDomainResource(this.transport);
    this.fiscalHandoff = new FiscalHandoffResource(this.transport);
    this.googleSheets = new GoogleSheetsResource(this.transport);
    this.integrations = new IntegrationsResource(this.transport);
    this.invoices = new InvoicesResource(this.transport);
    this.journeyGroups = new JourneyGroupsResource(this.transport);
    this.journeys = new JourneysResource(this.transport);
    this.oauth2 = new OAuth2Resource(this.transport);
    this.payments = new PaymentsResource(this.transport);
    this.payroll = new PayrollResource(this.transport);
    this.platformPayouts = new PlatformPayoutsResource(this.transport);
    this.pricing = new PricingResource(this.transport);
    this.providerSetup = new ProviderSetupResource(this.transport);
    this.receipts = new ReceiptsResource(this.transport);
    this.retentions = new RetentionsResource(this.transport);
    this.satBulkDownload = new SatBulkDownloadResource(this.transport);
    this.satCatalogs = new SatCatalogsResource(this.transport);
    this.satLists = new SatListsResource(this.transport);
    this.services = new ServicesResource(this.transport);
    this.teams = new TeamsResource(this.transport);
    this.users = new UsersResource(this.transport);
    this.webhooks = new WebhooksResource(this.transport);
    this.yourAccount = new YourAccountResource(this.transport);
  }

  /** Configured API v2 base URL. */
  get baseUrl(): string {
    return this.transport.baseUrl;
  }

  /**
   * Perform a low-level request against gigstack API v2 and receive the raw HTTP status,
   * headers, and full un-unwrapped response body (useful for inspecting top-level `operation` receipts).
   */
  rawRequest<T = unknown>(options: RawRequestOptions): Promise<RawResponse<T>> {
    return this.transport.rawRequest<T>(options);
  }

  /** Prevent accidental API key leakage in JSON serialization. */
  toJSON(): Record<string, unknown> {
    return this.transport.toJSON();
  }

  /** Prevent accidental API key leakage in Node `util.inspect`. */
  [Symbol.for("nodejs.util.inspect.custom")](): Record<string, unknown> {
    return this.transport.toJSON();
  }
}

export { Gigstack as GigstackClient };
