package gigstack

import (
	"context"
	"fmt"
	"net/http"
	"net/url"
	"os"
	"strings"
	"time"
)

// Client is the main entry point for calling the gigstack API v2.
// It is safe for concurrent use by multiple goroutines once constructed.
type Client struct {
	apiKey         string
	baseURL        *url.URL
	timeout        time.Duration
	maxRetries     int
	team           string
	defaultHeaders map[string]string
	httpClient     *http.Client
	sleepFn        SleepFunc
	jitterFn       func() float64

	// All 30 gigstack API v2 resource namespaces.
	AccountApprovals *AccountApprovalsResource
	APIKeys          *APIKeysResource
	Auth             *AuthResource
	Billing          *BillingResource
	Branding         *BrandingResource
	Clients          *ClientsResource
	Documents        *DocumentsResource
	EmailDomain      *EmailDomainResource
	FiscalHandoff    *FiscalHandoffResource
	GoogleSheets     *GoogleSheetsResource
	Integrations     *IntegrationsResource
	Invoices         *InvoicesResource
	JourneyGroups    *JourneyGroupsResource
	Journeys         *JourneysResource
	OAuth2           *OAuth2Resource
	Payments         *PaymentsResource
	Payroll          *PayrollResource
	PlatformPayouts  *PlatformPayoutsResource
	Pricing          *PricingResource
	ProviderSetup    *ProviderSetupResource
	Receipts         *ReceiptsResource
	Retentions       *RetentionsResource
	SatBulkDownload  *SatBulkDownloadResource
	SatCatalogs      *SatCatalogsResource
	SatLists         *SatListsResource
	Services         *ServicesResource
	Teams            *TeamsResource
	Users            *UsersResource
	Webhooks         *WebhooksResource
	YourAccount      *YourAccountResource
}

// NewClient constructs a new gigstack API v2 client with the supplied options.
//
// Environment fallbacks when options are omitted:
//   - GIGSTACK_API_KEY
//   - GIGSTACK_BASE_URL (defaults to https://api.gigstack.io/v2)
//   - GIGSTACK_TEAM
//
// An API key is optional at initialization so public endpoints (such as /health,
// /pricing, /auth/sandbox, and /oauth2/*) can be called without credentials.
// Calling an authenticated endpoint without an API key returns *AuthenticationError.
func NewClient(opts ...Option) (*Client, error) {
	cfg := clientConfig{
		timeout:    DefaultTimeout,
		maxRetries: DefaultMaxRetries,
		sleepFn:    defaultSleep,
	}
	for _, opt := range opts {
		if opt != nil {
			opt(&cfg)
		}
	}

	apiKey := cfg.apiKey
	if !cfg.apiKeySet {
		apiKey = os.Getenv("GIGSTACK_API_KEY")
	}

	rawBaseURL := cfg.baseURL
	if !cfg.baseURLSet {
		if envBase := strings.TrimSpace(os.Getenv("GIGSTACK_BASE_URL")); envBase != "" {
			rawBaseURL = envBase
		} else {
			rawBaseURL = DefaultBaseURL
		}
	}

	parsedBaseURL, err := validateBaseURL(rawBaseURL)
	if err != nil {
		return nil, err
	}

	if cfg.timeoutSet && cfg.timeout <= 0 {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "timeout must be positive", Code: "invalid_option"},
		}
	}
	if cfg.maxRetriesSet && cfg.maxRetries < 0 {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "maxRetries must not be negative", Code: "invalid_option"},
		}
	}

	team := strings.TrimSpace(cfg.team)
	if !cfg.teamSet {
		team = strings.TrimSpace(os.Getenv("GIGSTACK_TEAM"))
	}

	// Build a dedicated *http.Client with redirects strictly disabled so
	// Authorization: Bearer headers can never leak across origins.
	var hc *http.Client
	if cfg.httpClient != nil {
		copied := *cfg.httpClient
		copied.CheckRedirect = func(*http.Request, []*http.Request) error {
			return errRedirectBlocked
		}
		hc = &copied
	} else {
		hc = &http.Client{
			CheckRedirect: func(*http.Request, []*http.Request) error {
				return errRedirectBlocked
			},
		}
	}

	sleepFn := cfg.sleepFn
	if sleepFn == nil {
		sleepFn = defaultSleep
	}

	defaultHeaders := make(map[string]string, len(cfg.defaultHeaders))
	for k, v := range cfg.defaultHeaders {
		defaultHeaders[k] = v
	}

	c := &Client{
		apiKey:         strings.TrimSpace(apiKey),
		baseURL:        parsedBaseURL,
		timeout:        cfg.timeout,
		maxRetries:     cfg.maxRetries,
		team:           team,
		defaultHeaders: defaultHeaders,
		httpClient:     hc,
		sleepFn:        sleepFn,
		jitterFn:       cfg.jitterFn,
	}

	c.AccountApprovals = &AccountApprovalsResource{client: c}
	c.APIKeys = &APIKeysResource{client: c}
	c.Auth = &AuthResource{client: c}
	c.Billing = &BillingResource{client: c}
	c.Branding = &BrandingResource{client: c}
	c.Clients = &ClientsResource{client: c}
	c.Documents = &DocumentsResource{client: c}
	c.EmailDomain = &EmailDomainResource{client: c}
	c.FiscalHandoff = &FiscalHandoffResource{client: c}
	c.GoogleSheets = &GoogleSheetsResource{client: c}
	c.Integrations = &IntegrationsResource{client: c}
	c.Invoices = &InvoicesResource{client: c}
	c.JourneyGroups = &JourneyGroupsResource{client: c}
	c.Journeys = &JourneysResource{client: c}
	c.OAuth2 = &OAuth2Resource{client: c}
	c.Payments = &PaymentsResource{client: c}
	c.Payroll = &PayrollResource{client: c}
	c.PlatformPayouts = &PlatformPayoutsResource{client: c}
	c.Pricing = &PricingResource{client: c}
	c.ProviderSetup = &ProviderSetupResource{client: c}
	c.Receipts = &ReceiptsResource{client: c}
	c.Retentions = &RetentionsResource{client: c}
	c.SatBulkDownload = &SatBulkDownloadResource{client: c}
	c.SatCatalogs = &SatCatalogsResource{client: c}
	c.SatLists = &SatListsResource{client: c}
	c.Services = &ServicesResource{client: c}
	c.Teams = &TeamsResource{client: c}
	c.Users = &UsersResource{client: c}
	c.Webhooks = &WebhooksResource{client: c}
	c.YourAccount = &YourAccountResource{client: c}

	return c, nil
}

// BaseURL returns the normalized base URL configured for the client.
func (c *Client) BaseURL() string {
	if c == nil || c.baseURL == nil {
		return ""
	}
	return c.baseURL.String()
}

// String formats a safe debug summary of the client without ever exposing the API key.
func (c *Client) String() string {
	if c == nil {
		return "<nil *gigstack.Client>"
	}
	hasKey := c.apiKey != ""
	return fmt.Sprintf("gigstack.Client{baseURL=%q, hasAPIKey=%t, team=%q}", c.BaseURL(), hasKey, c.team)
}

// GoString formats a safe Go-syntax representation without ever exposing the API key.
func (c *Client) GoString() string {
	return c.String()
}

// RawRequest executes an authenticated API v2 request and returns the full
// HTTP status, headers, raw body bytes, and parsed envelope without unwrapping "data".
// This is useful for inspecting top-level sibling keys (such as "operation" on
// webhook create/update) or custom response headers.
func (c *Client) RawRequest(ctx context.Context, method, path string, body any, opts ...RequestOption) (*RawResponse, error) {
	upper := strings.ToUpper(strings.TrimSpace(method))
	if upper == "" {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "HTTP method must not be empty", Code: "invalid_method"},
		}
	}
	ct := ""
	if body != nil && upper != http.MethodGet && upper != http.MethodHead {
		ct = "application/json"
	}
	return c.doRaw(ctx, requestSpec{
		method:      upper,
		path:        path,
		body:        body,
		contentType: ct,
		auth:        "bearer",
		unwrapMode:  "raw",
	}, opts...)
}
