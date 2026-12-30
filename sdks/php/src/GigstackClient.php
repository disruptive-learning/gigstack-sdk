<?php

declare(strict_types=1);

namespace Gigstack;

use Gigstack\Http\HttpClientInterface;
use Gigstack\Http\HttpResponse;
use Gigstack\Http\Transport;
use Gigstack\Resource\APIKeysResource;
use Gigstack\Resource\AccountApprovalsResource;
use Gigstack\Resource\AuthResource;
use Gigstack\Resource\BillingResource;
use Gigstack\Resource\BrandingResource;
use Gigstack\Resource\ClientsResource;
use Gigstack\Resource\DocumentsResource;
use Gigstack\Resource\EmailDomainResource;
use Gigstack\Resource\FiscalHandoffResource;
use Gigstack\Resource\GoogleSheetsResource;
use Gigstack\Resource\IntegrationsResource;
use Gigstack\Resource\InvoicesResource;
use Gigstack\Resource\JourneyGroupsResource;
use Gigstack\Resource\JourneysResource;
use Gigstack\Resource\OAuth2Resource;
use Gigstack\Resource\PaymentsResource;
use Gigstack\Resource\PayrollResource;
use Gigstack\Resource\PlatformPayoutsResource;
use Gigstack\Resource\PricingResource;
use Gigstack\Resource\ProviderSetupResource;
use Gigstack\Resource\ReceiptsResource;
use Gigstack\Resource\RetentionsResource;
use Gigstack\Resource\SatBulkDownloadResource;
use Gigstack\Resource\SatCatalogsResource;
use Gigstack\Resource\SatListsResource;
use Gigstack\Resource\ServicesResource;
use Gigstack\Resource\TeamsResource;
use Gigstack\Resource\UsersResource;
use Gigstack\Resource\WebhooksResource;
use Gigstack\Resource\YourAccountResource;

/**
 * Official gigstack API v2 PHP client wiring all 30 resource namespaces (378 operations).
 */
final class GigstackClient
{
    public readonly Config $config;
    private readonly Transport $transport;

    public readonly AccountApprovalsResource $accountApprovals;
    public readonly APIKeysResource $apiKeys;
    public readonly AuthResource $auth;
    public readonly BillingResource $billing;
    public readonly BrandingResource $branding;
    public readonly ClientsResource $clients;
    public readonly DocumentsResource $documents;
    public readonly EmailDomainResource $emailDomain;
    public readonly FiscalHandoffResource $fiscalHandoff;
    public readonly GoogleSheetsResource $googleSheets;
    public readonly IntegrationsResource $integrations;
    public readonly InvoicesResource $invoices;
    public readonly JourneyGroupsResource $journeyGroups;
    public readonly JourneysResource $journeys;
    public readonly OAuth2Resource $oauth2;
    public readonly PaymentsResource $payments;
    public readonly PayrollResource $payroll;
    public readonly PlatformPayoutsResource $platformPayouts;
    public readonly PricingResource $pricing;
    public readonly ProviderSetupResource $providerSetup;
    public readonly ReceiptsResource $receipts;
    public readonly RetentionsResource $retentions;
    public readonly SatBulkDownloadResource $satBulkDownload;
    public readonly SatCatalogsResource $satCatalogs;
    public readonly SatListsResource $satLists;
    public readonly ServicesResource $services;
    public readonly TeamsResource $teams;
    public readonly UsersResource $users;
    public readonly WebhooksResource $webhooks;
    public readonly YourAccountResource $yourAccount;

    /**
     * Create a new gigstack API v2 client.
     *
     * Pass either a Config instance or individual configuration options.
     * Environment variable fallbacks: GIGSTACK_API_KEY, GIGSTACK_BASE_URL, GIGSTACK_TEAM.
     * apiKey is optional at construction so public and OAuth 2.0 endpoints work without a key;
     * calling a bearer-authenticated endpoint without a key throws AuthenticationException client-side.
     *
     * @param string|Config|null         $apiKey         API key or Config instance
     * @param array<string, string>      $defaultHeaders Additional headers merged below SDK headers
     * @param (callable(int): void)|null $sleeper        Optional sleeper callable (ms) for retry backoff testing
     * @param (callable(): int)|null     $jitterProvider Optional jitter provider (ms) for deterministic retry testing
     */
    public function __construct(
        string|Config|null $apiKey = null,
        ?string $baseUrl = null,
        float $timeout = Config::DEFAULT_TIMEOUT,
        int $maxRetries = Config::DEFAULT_MAX_RETRIES,
        ?string $team = null,
        array $defaultHeaders = [],
        ?HttpClientInterface $httpClient = null,
        ?callable $sleeper = null,
        ?callable $jitterProvider = null,
    ) {
        if ($apiKey instanceof Config) {
            $this->config = $apiKey;
        } else {
            $this->config = new Config(
                apiKey: $apiKey,
                baseUrl: $baseUrl,
                timeout: $timeout,
                maxRetries: $maxRetries,
                team: $team,
                defaultHeaders: $defaultHeaders,
            );
        }

        $this->transport = new Transport(
            config: $this->config,
            httpClient: $httpClient,
            sleeper: $sleeper,
            jitterProvider: $jitterProvider,
        );

        $this->accountApprovals = new AccountApprovalsResource($this->transport);
        $this->apiKeys = new APIKeysResource($this->transport);
        $this->auth = new AuthResource($this->transport);
        $this->billing = new BillingResource($this->transport);
        $this->branding = new BrandingResource($this->transport);
        $this->clients = new ClientsResource($this->transport);
        $this->documents = new DocumentsResource($this->transport);
        $this->emailDomain = new EmailDomainResource($this->transport);
        $this->fiscalHandoff = new FiscalHandoffResource($this->transport);
        $this->googleSheets = new GoogleSheetsResource($this->transport);
        $this->integrations = new IntegrationsResource($this->transport);
        $this->invoices = new InvoicesResource($this->transport);
        $this->journeyGroups = new JourneyGroupsResource($this->transport);
        $this->journeys = new JourneysResource($this->transport);
        $this->oauth2 = new OAuth2Resource($this->transport);
        $this->payments = new PaymentsResource($this->transport);
        $this->payroll = new PayrollResource($this->transport);
        $this->platformPayouts = new PlatformPayoutsResource($this->transport);
        $this->pricing = new PricingResource($this->transport);
        $this->providerSetup = new ProviderSetupResource($this->transport);
        $this->receipts = new ReceiptsResource($this->transport);
        $this->retentions = new RetentionsResource($this->transport);
        $this->satBulkDownload = new SatBulkDownloadResource($this->transport);
        $this->satCatalogs = new SatCatalogsResource($this->transport);
        $this->satLists = new SatListsResource($this->transport);
        $this->services = new ServicesResource($this->transport);
        $this->teams = new TeamsResource($this->transport);
        $this->users = new UsersResource($this->transport);
        $this->webhooks = new WebhooksResource($this->transport);
        $this->yourAccount = new YourAccountResource($this->transport);
    }

    /**
     * Perform a raw API request returning the full HttpResponse (status code, headers, raw body)
     * with full authentication, validation, redirect blocking, and retry semantics.
     *
     * @param array<string, mixed>      $query
     * @param array<string, mixed>|null $body
     */
    public function rawRequest(
        string $method,
        string $relativePath,
        array $query = [],
        ?array $body = null,
        ?RequestOptions $options = null,
        string $auth = Transport::AUTH_BEARER,
        ?string $contentType = null,
    ): HttpResponse {
        return $this->transport->sendRaw(
            method: $method,
            relativePath: $relativePath,
            query: $query,
            body: $body,
            options: $options,
            auth: $auth,
            contentType: $contentType,
        );
    }

    /**
     * Redact sensitive credentials in debug output.
     *
     * @return array<string, mixed>
     */
    public function __debugInfo(): array
    {
        return [
            'config' => $this->config,
        ];
    }
}
