package gigstack

import (
	"context"
	"net/http"
	"regexp"
	"strings"
	"time"
)

const (
	// Version is the semantic version of the gigstack Go SDK.
	Version = "0.1.0"
	// DefaultBaseURL is the production base URL for gigstack API v2.
	DefaultBaseURL = "https://api.gigstack.io/v2"
	// DefaultTimeout is the default per-request HTTP timeout.
	DefaultTimeout = 60 * time.Second
	// DefaultMaxRetries is the default maximum retry count for safe read requests.
	DefaultMaxRetries = 2
	// UserAgent is the User-Agent header sent on every SDK request.
	UserAgent = "gigstack-sdk-go/" + Version
)

var idempotencyKeyPattern = regexp.MustCompile(`^[A-Za-z0-9._:-]{8,128}$`)

// SleepFunc pauses execution for duration d or until ctx is canceled.
type SleepFunc func(ctx context.Context, d time.Duration) error

type clientConfig struct {
	apiKey         string
	apiKeySet      bool
	baseURL        string
	baseURLSet     bool
	timeout        time.Duration
	timeoutSet     bool
	maxRetries     int
	maxRetriesSet  bool
	team           string
	teamSet        bool
	defaultHeaders map[string]string
	httpClient     *http.Client
	sleepFn        SleepFunc
	jitterFn       func() float64
}

// Option configures a Client created with NewClient.
type Option func(*clientConfig)

// WithAPIKey sets the gigstack API key or OAuth 2.0 access token.
// When omitted, NewClient falls back to the GIGSTACK_API_KEY environment variable.
// An API key is optional at client initialization so public and OAuth 2.0 endpoints
// can be called without credentials.
func WithAPIKey(apiKey string) Option {
	return func(c *clientConfig) {
		c.apiKey = apiKey
		c.apiKeySet = true
	}
}

// WithBaseURL overrides the API v2 base URL.
// When omitted, NewClient falls back to GIGSTACK_BASE_URL, then DefaultBaseURL.
// Only https:// URLs are permitted (http:// is allowed strictly on localhost, 127.0.0.1, or [::1]).
func WithBaseURL(baseURL string) Option {
	return func(c *clientConfig) {
		c.baseURL = baseURL
		c.baseURLSet = true
	}
}

// WithTimeout sets the default per-request timeout.
func WithTimeout(d time.Duration) Option {
	return func(c *clientConfig) {
		c.timeout = d
		c.timeoutSet = true
	}
}

// WithMaxRetries sets the maximum number of automatic retries for safe requests.
func WithMaxRetries(n int) Option {
	return func(c *clientConfig) {
		c.maxRetries = n
		c.maxRetriesSet = true
	}
}

// WithTeam sets the default gigstack Connect team ID appended as ?team=<id>.
// When omitted, NewClient falls back to the GIGSTACK_TEAM environment variable.
func WithTeam(team string) Option {
	return func(c *clientConfig) {
		c.team = team
		c.teamSet = true
	}
}

// WithHeaders adds default HTTP headers sent with every request.
// Default headers never override Authorization or User-Agent.
func WithHeaders(headers map[string]string) Option {
	return func(c *clientConfig) {
		if c.defaultHeaders == nil {
			c.defaultHeaders = make(map[string]string, len(headers))
		}
		for k, v := range headers {
			c.defaultHeaders[k] = v
		}
	}
}

// WithHTTPClient provides a custom *http.Client (for example with a custom Transport).
// The SDK clones the client configuration and always disables HTTP redirect following
// so Bearer tokens cannot leak across origins.
func WithHTTPClient(hc *http.Client) Option {
	return func(c *clientConfig) {
		c.httpClient = hc
	}
}

// WithSleep overrides the sleep function used between retries.
// This allows tests to run retry logic deterministically without real sleeps.
func WithSleep(fn SleepFunc) Option {
	return func(c *clientConfig) {
		c.sleepFn = fn
	}
}

// withJitter allows tests to provide a deterministic jitter ratio in [0, 1).
func withJitter(fn func() float64) Option {
	return func(c *clientConfig) {
		c.jitterFn = fn
	}
}

type requestConfig struct {
	team           string
	teamSet        bool
	idempotencyKey string
	timeout        time.Duration
	timeoutSet     bool
	maxRetries     int
	maxRetriesSet  bool
	headers        map[string]string
	retryWrites    bool
	query          Params
}

// RequestOption customizes an individual API request.
type RequestOption func(*requestConfig)

// WithRequestTeam overrides the client's default gigstack Connect team ID for this request.
// If the query parameters or request body also contain a different "team" value,
// the SDK returns a *ValidationError before sending the request.
func WithRequestTeam(team string) RequestOption {
	return func(rc *requestConfig) {
		rc.team = strings.TrimSpace(team)
		rc.teamSet = true
	}
}

// WithIdempotencyKey sets the Idempotency-Key HTTP header for this request.
// The key must match ^[A-Za-z0-9._:-]{8,128}$ or a *ValidationError is returned.
func WithIdempotencyKey(key string) RequestOption {
	return func(rc *requestConfig) {
		rc.idempotencyKey = key
	}
}

// WithRequestTimeout overrides the timeout for this request.
func WithRequestTimeout(d time.Duration) RequestOption {
	return func(rc *requestConfig) {
		rc.timeout = d
		rc.timeoutSet = true
	}
}

// WithRequestMaxRetries overrides the maximum retry count for this request.
func WithRequestMaxRetries(n int) RequestOption {
	return func(rc *requestConfig) {
		rc.maxRetries = n
		rc.maxRetriesSet = true
	}
}

// WithRequestHeaders adds custom HTTP headers for this request.
func WithRequestHeaders(headers map[string]string) RequestOption {
	return func(rc *requestConfig) {
		if rc.headers == nil {
			rc.headers = make(map[string]string, len(headers))
		}
		for k, v := range headers {
			rc.headers[k] = v
		}
	}
}

// WithRetryWrites opts into retrying write requests (POST/PUT/PATCH/DELETE)
// on transient 429 or 502/503/504 errors. Retrying writes only takes effect
// when WithIdempotencyKey is also provided on the same request.
func WithRetryWrites(retry bool) RequestOption {
	return func(rc *requestConfig) {
		rc.retryWrites = retry
	}
}

// WithRequestQuery adds extra query string parameters for this request.
func WithRequestQuery(query Params) RequestOption {
	return func(rc *requestConfig) {
		if len(query) == 0 {
			return
		}
		if rc.query == nil {
			rc.query = make(Params, len(query))
		}
		for k, v := range query {
			rc.query[k] = v
		}
	}
}
