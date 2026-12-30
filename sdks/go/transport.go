package gigstack

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"math"
	"math/rand/v2"
	"net"
	"net/http"
	"net/url"
	"sort"
	"strings"
	"time"
)

var errRedirectBlocked = errors.New("HTTP redirects are disabled to prevent credential leakage")

type requestSpec struct {
	method      string
	path        string
	query       Params
	body        any
	contentType string // "", "application/json", "multipart/form-data", "application/x-www-form-urlencoded"
	auth        string // "bearer", "none", "oauth2_public"
	unwrapMode  string // "data", "page", "raw"
}

// validateBaseURL enforces HTTPS-only (allowing http strictly on localhost/127.0.0.1/[::1])
// and rejects embedded credentials, query strings, and fragments.
func validateBaseURL(raw string) (*url.URL, error) {
	trimmed := strings.TrimSpace(raw)
	if trimmed == "" {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "base URL must not be empty", Code: "invalid_base_url"},
		}
	}
	if strings.ContainsAny(trimmed, "?#") {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "base URL must not contain query parameters or fragments", Code: "invalid_base_url"},
		}
	}

	u, err := url.Parse(trimmed)
	if err != nil || u.Scheme == "" || u.Host == "" {
		return nil, &ValidationError{
			baseErr: baseErr{Message: fmt.Sprintf("invalid base URL: %q", raw), Code: "invalid_base_url", Err: err},
		}
	}
	if u.User != nil {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "base URL must not contain embedded credentials", Code: "invalid_base_url"},
		}
	}
	if u.RawQuery != "" || u.Fragment != "" {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "base URL must not contain query parameters or fragments", Code: "invalid_base_url"},
		}
	}

	scheme := strings.ToLower(u.Scheme)
	host := strings.ToLower(u.Hostname())
	switch scheme {
	case "https":
		// Allowed for any host
	case "http":
		if host != "localhost" && host != "127.0.0.1" && host != "::1" {
			return nil, &ValidationError{
				baseErr: baseErr{Message: "base URL must use https (http is only allowed for localhost, 127.0.0.1, or [::1])", Code: "invalid_base_url"},
			}
		}
	default:
		return nil, &ValidationError{
			baseErr: baseErr{Message: fmt.Sprintf("unsupported base URL scheme %q (expected https)", u.Scheme), Code: "invalid_base_url"},
		}
	}

	u.Scheme = scheme
	u.Path = strings.TrimRight(u.Path, "/")
	u.RawPath = ""
	return u, nil
}

// validatePathParam rejects empty values, path traversal sequences, separators,
// query/fragment delimiters, encoded dots (%2e), and ASCII control characters.
func validatePathParam(name, value string) error {
	if value == "" {
		return &ValidationError{
			baseErr: baseErr{Message: fmt.Sprintf("path parameter %q must not be empty", name), Code: "invalid_path_param"},
		}
	}
	if value == "." || value == ".." || strings.Contains(value, "..") {
		return &ValidationError{
			baseErr: baseErr{Message: fmt.Sprintf("path parameter %q contains forbidden path traversal segment", name), Code: "invalid_path_param"},
		}
	}
	if strings.Contains(strings.ToLower(value), "%2e") {
		return &ValidationError{
			baseErr: baseErr{Message: fmt.Sprintf("path parameter %q contains forbidden encoded dot sequence", name), Code: "invalid_path_param"},
		}
	}
	for i := 0; i < len(value); i++ {
		b := value[i]
		if b < 0x20 || b == 0x7f || b == '/' || b == '\\' || b == '?' || b == '#' {
			return &ValidationError{
				baseErr: baseErr{Message: fmt.Sprintf("path parameter %q contains forbidden character", name), Code: "invalid_path_param"},
			}
		}
	}
	return nil
}

// interpolatePath validates and URL-escapes every placeholder in template.
func interpolatePath(template string, params map[string]string) (string, error) {
	result := template
	for name, value := range params {
		if err := validatePathParam(name, value); err != nil {
			return "", err
		}
		escaped := url.PathEscape(value)
		result = strings.ReplaceAll(result, "{"+name+"}", escaped)
	}
	return result, nil
}

// buildRequestURL resolves relativePath against baseURL, enforces prefix containment,
// and appends sorted query parameters.
func (c *Client) buildRequestURL(relativePath string, query Params) (string, error) {
	if !strings.HasPrefix(relativePath, "/") {
		relativePath = "/" + relativePath
	}
	if strings.ContainsAny(relativePath, "?#\\") {
		return "", &ValidationError{
			baseErr: baseErr{Message: "request path contains forbidden characters", Code: "invalid_path"},
		}
	}

	rawTarget := c.baseURL.String() + relativePath
	resolved, err := url.Parse(rawTarget)
	if err != nil {
		return "", &ValidationError{
			baseErr: baseErr{Message: "invalid request URL", Code: "invalid_path", Err: err},
		}
	}

	// Ensure path resolution cannot escape the configured baseURL prefix or host.
	if !strings.EqualFold(resolved.Scheme, c.baseURL.Scheme) || !strings.EqualFold(resolved.Host, c.baseURL.Host) {
		return "", &ValidationError{
			baseErr: baseErr{Message: "resolved request URL escaped configured base URL host", Code: "invalid_path"},
		}
	}
	basePrefix := c.baseURL.Path
	if basePrefix != "" {
		if resolved.Path != basePrefix && !strings.HasPrefix(resolved.Path, basePrefix+"/") {
			return "", &ValidationError{
				baseErr: baseErr{Message: "resolved request URL escaped configured base URL path prefix", Code: "invalid_path"},
			}
		}
	}
	// Reject any residual dot-segment traversal after decoding.
	for _, seg := range strings.Split(resolved.Path, "/") {
		if seg == ".." || seg == "." {
			return "", &ValidationError{
				baseErr: baseErr{Message: "resolved request URL contains forbidden path traversal segment", Code: "invalid_path"},
			}
		}
	}

	if len(query) > 0 {
		q := url.Values{}
		keys := make([]string, 0, len(query))
		for k := range query {
			keys = append(keys, k)
		}
		sort.Strings(keys)
		for _, k := range keys {
			appendQueryValue(q, k, query[k])
		}
		resolved.RawQuery = q.Encode()
	}

	return resolved.String(), nil
}

func appendQueryValue(q url.Values, key string, val any) {
	if val == nil {
		return
	}
	switch v := val.(type) {
	case string:
		q.Add(key, v)
	case []string:
		for _, s := range v {
			q.Add(key, s)
		}
	case []any:
		for _, item := range v {
			if item != nil {
				q.Add(key, fmt.Sprint(item))
			}
		}
	case map[string]any:
		// Support bracketed filter syntax such as created[gte], created[lte].
		subKeys := make([]string, 0, len(v))
		for sk := range v {
			subKeys = append(subKeys, sk)
		}
		sort.Strings(subKeys)
		for _, sk := range subKeys {
			appendQueryValue(q, fmt.Sprintf("%s[%s]", key, sk), v[sk])
		}
	case Params:
		subKeys := make([]string, 0, len(v))
		for sk := range v {
			subKeys = append(subKeys, sk)
		}
		sort.Strings(subKeys)
		for _, sk := range subKeys {
			appendQueryValue(q, fmt.Sprintf("%s[%s]", key, sk), v[sk])
		}
	default:
		q.Add(key, fmt.Sprint(v))
	}
}

func defaultSleep(ctx context.Context, d time.Duration) error {
	if d <= 0 {
		return nil
	}
	timer := time.NewTimer(d)
	defer timer.Stop()
	select {
	case <-ctx.Done():
		return ctx.Err()
	case <-timer.C:
		return nil
	}
}

func (c *Client) do(ctx context.Context, spec requestSpec, opts ...RequestOption) (any, error) {
	rawResp, err := c.doRaw(ctx, spec, opts...)
	if err != nil {
		return nil, err
	}
	return unwrapResponse(rawResp, spec.unwrapMode)
}

func (c *Client) doPage(ctx context.Context, spec requestSpec, opts ...RequestOption) (*Page[Object], error) {
	spec.unwrapMode = "page"
	rawResp, err := c.doRaw(ctx, spec, opts...)
	if err != nil {
		return nil, err
	}
	unwrapped, err := unwrapResponse(rawResp, "raw")
	if err != nil {
		return nil, err
	}
	return parsePage(unwrapped)
}

func (c *Client) doRaw(ctx context.Context, spec requestSpec, opts ...RequestOption) (*RawResponse, error) {
	if ctx == nil {
		ctx = context.Background()
	}

	var rc requestConfig
	for _, opt := range opts {
		if opt != nil {
			opt(&rc)
		}
	}

	if rc.maxRetriesSet && rc.maxRetries < 0 {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "maxRetries must not be negative", Code: "invalid_option"},
		}
	}
	if rc.timeoutSet && rc.timeout <= 0 {
		return nil, &ValidationError{
			baseErr: baseErr{Message: "timeout must be positive", Code: "invalid_option"},
		}
	}

	// Validate Idempotency-Key client-side when provided.
	if rc.idempotencyKey != "" && !idempotencyKeyPattern.MatchString(rc.idempotencyKey) {
		return nil, &ValidationError{
			baseErr: baseErr{
				Message: "Idempotency-Key must match ^[A-Za-z0-9._:-]{8,128}$",
				Code:    "invalid_idempotency_key",
			},
		}
	}

	// Enforce Bearer credential client-side for authenticated endpoints.
	if spec.auth == "bearer" && strings.TrimSpace(c.apiKey) == "" {
		return nil, &AuthenticationError{
			baseErr: baseErr{
				Message: "API key is required for authenticated endpoints (set WithAPIKey or GIGSTACK_API_KEY)",
				Code:    "missing_api_key",
			},
		}
	}

	// Merge query parameters and check Connect team conflicts.
	mergedQuery := cloneParams(spec.query)
	if len(rc.query) > 0 {
		if mergedQuery == nil {
			mergedQuery = make(Params, len(rc.query))
		}
		for k, v := range rc.query {
			if k == "team" {
				if existing, ok := mergedQuery["team"]; ok && existing != nil && fmt.Sprint(existing) != "" && fmt.Sprint(v) != "" && fmt.Sprint(existing) != fmt.Sprint(v) {
					return nil, &ValidationError{
						baseErr: baseErr{
							Message: fmt.Sprintf("conflicting team values in query (%v vs %v)", existing, v),
							Code:    "team_conflict",
						},
					}
				}
			}
			mergedQuery[k] = v
		}
	}

	effectiveTeam := c.team
	if rc.teamSet {
		effectiveTeam = rc.team
	}

	if err := checkTeamConflicts(effectiveTeam, mergedQuery, spec.body); err != nil {
		return nil, err
	}
	if effectiveTeam != "" {
		if mergedQuery == nil {
			mergedQuery = Params{}
		}
		if existing, exists := mergedQuery["team"]; !exists || existing == nil || fmt.Sprint(existing) == "" {
			mergedQuery["team"] = effectiveTeam
		}
	}

	// Build request URL.
	targetURL, err := c.buildRequestURL(spec.path, mergedQuery)
	if err != nil {
		return nil, err
	}

	// Encode request body once so safe retries can replay identical bytes.
	bodyBytes, contentType, err := encodeRequestBody(spec.method, spec.contentType, spec.body)
	if err != nil {
		return nil, err
	}

	timeout := c.timeout
	if rc.timeoutSet {
		timeout = rc.timeout
	}
	maxRetries := c.maxRetries
	if rc.maxRetriesSet {
		maxRetries = rc.maxRetries
	}

	isRead := spec.method == http.MethodGet || spec.method == http.MethodHead
	canRetryWrite := !isRead && rc.retryWrites && rc.idempotencyKey != ""

	var lastErr error
	for attempt := 0; attempt <= maxRetries; attempt++ {
		if attempt > 0 {
			var retryAfter *time.Duration
			var rle *RateLimitError
			if errors.As(lastErr, &rle) {
				retryAfter = rle.RetryAfter
			}
			delay := c.computeBackoff(attempt, retryAfter)
			if sleepErr := c.sleepFn(ctx, delay); sleepErr != nil {
				return nil, classifyContextError(sleepErr, "not_received")
			}
		}

		// Fail fast if caller context is already canceled/expired before sending.
		if ctxErr := ctx.Err(); ctxErr != nil {
			return nil, classifyContextError(ctxErr, "not_received")
		}

		attemptCtx := ctx
		var cancel context.CancelFunc
		if timeout > 0 {
			attemptCtx, cancel = context.WithTimeout(ctx, timeout)
		}

		var bodyReader io.Reader
		if len(bodyBytes) > 0 {
			bodyReader = bytes.NewReader(bodyBytes)
		}

		req, err := http.NewRequestWithContext(attemptCtx, spec.method, targetURL, bodyReader)
		if err != nil {
			if cancel != nil {
				cancel()
			}
			return nil, &ValidationError{
				baseErr: baseErr{Message: fmt.Sprintf("failed to construct HTTP request: %v", err), Err: err},
			}
		}

		// Apply headers in precedence order:
		// defaultHeaders < requestHeaders < Idempotency-Key < Content-Type < Authorization & User-Agent.
		for k, v := range c.defaultHeaders {
			if isProtectedHeader(k) {
				continue
			}
			req.Header.Set(k, v)
		}
		for k, v := range rc.headers {
			if isProtectedHeader(k) {
				continue
			}
			req.Header.Set(k, v)
		}
		if rc.idempotencyKey != "" {
			req.Header.Set("Idempotency-Key", rc.idempotencyKey)
		}
		if contentType != "" {
			req.Header.Set("Content-Type", contentType)
		}
		req.Header.Set("Accept", "application/json, */*")
		req.Header.Set("User-Agent", UserAgent)
		if spec.auth == "bearer" && c.apiKey != "" {
			req.Header.Set("Authorization", "Bearer "+c.apiKey)
		}

		resp, doErr := c.httpClient.Do(req)
		if doErr != nil {
			if cancel != nil {
				cancel()
			}
			classified := classifyTransportError(doErr, ctx, attemptCtx)
			lastErr = classified

			// Never retry blocked redirects, client cancellations, or writes on transport errors.
			if isRead && attempt < maxRetries && isRetryableTransportError(classified, ctx) {
				continue
			}
			return nil, classified
		}

		respBody, readErr := io.ReadAll(resp.Body)
		_ = resp.Body.Close()
		if cancel != nil {
			cancel()
		}
		if readErr != nil {
			classified := classifyTransportError(readErr, ctx, attemptCtx)
			lastErr = classified
			if isRead && attempt < maxRetries && isRetryableTransportError(classified, ctx) {
				continue
			}
			return nil, classified
		}

		if resp.StatusCode >= 400 {
			apiErr := parseAPIError(resp.StatusCode, resp.Header, respBody)
			lastErr = apiErr

			if attempt < maxRetries {
				if isRead && isRetryableReadStatus(resp.StatusCode, apiErr) {
					continue
				}
				if canRetryWrite && isRetryableWriteStatus(resp.StatusCode, apiErr) {
					continue
				}
			}
			return nil, apiErr
		}

		// HTTP 2xx: check for {"success": false} negative-200 envelope!
		rawResp, err := parseSuccessResponse(resp.StatusCode, resp.Header, respBody)
		if err != nil {
			return nil, err
		}
		return rawResp, nil
	}

	return nil, lastErr
}

func isProtectedHeader(k string) bool {
	return strings.EqualFold(k, "Authorization") ||
		strings.EqualFold(k, "User-Agent") ||
		strings.EqualFold(k, "X-Gigstack-Client")
}

func checkTeamConflicts(effectiveTeam string, query Params, body any) error {
	queryTeam := ""
	if query != nil {
		if v, ok := query["team"]; ok && v != nil {
			queryTeam = strings.TrimSpace(fmt.Sprint(v))
		}
	}

	bodyTeam := ""
	switch b := body.(type) {
	case Params:
		if v, ok := b["team"]; ok && v != nil {
			bodyTeam = strings.TrimSpace(fmt.Sprint(v))
		}
	case map[string]any:
		if v, ok := b["team"]; ok && v != nil {
			bodyTeam = strings.TrimSpace(fmt.Sprint(v))
		}
	}

	if effectiveTeam != "" && queryTeam != "" && effectiveTeam != queryTeam {
		return &ValidationError{
			baseErr: baseErr{
				Message: fmt.Sprintf("conflicting team IDs: option %q vs query %q", effectiveTeam, queryTeam),
				Code:    "team_conflict",
			},
		}
	}
	if effectiveTeam != "" && bodyTeam != "" && effectiveTeam != bodyTeam {
		return &ValidationError{
			baseErr: baseErr{
				Message: fmt.Sprintf("conflicting team IDs: option %q vs body %q", effectiveTeam, bodyTeam),
				Code:    "team_conflict",
			},
		}
	}
	if queryTeam != "" && bodyTeam != "" && queryTeam != bodyTeam {
		return &ValidationError{
			baseErr: baseErr{
				Message: fmt.Sprintf("conflicting team IDs: query %q vs body %q", queryTeam, bodyTeam),
				Code:    "team_conflict",
			},
		}
	}
	return nil
}

func encodeRequestBody(method, declaredContentType string, body any) ([]byte, string, error) {
	// Never send a body on GET/HEAD (e.g. GET /v2/teams/{id}/series quirk).
	if method == http.MethodGet || method == http.MethodHead {
		return nil, "", nil
	}

	switch declaredContentType {
	case "multipart/form-data":
		return buildMultipartBody(body)

	case "application/x-www-form-urlencoded":
		form := url.Values{}
		switch v := body.(type) {
		case nil:
		case url.Values:
			form = v
		case Params:
			for k, val := range v {
				if val != nil {
					form.Set(k, fmt.Sprint(val))
				}
			}
		case map[string]any:
			for k, val := range v {
				if val != nil {
					form.Set(k, fmt.Sprint(val))
				}
			}
		case map[string]string:
			for k, val := range v {
				form.Set(k, val)
			}
		default:
			raw, err := json.Marshal(v)
			if err != nil {
				return nil, "", &ValidationError{
					baseErr: baseErr{Message: fmt.Sprintf("failed to encode form body: %v", err), Err: err},
				}
			}
			var m map[string]any
			if err := json.Unmarshal(raw, &m); err == nil {
				for k, val := range m {
					if val != nil {
						form.Set(k, fmt.Sprint(val))
					}
				}
			}
		}
		return []byte(form.Encode()), "application/x-www-form-urlencoded", nil

	case "application/json":
		if body == nil {
			return []byte("{}"), "application/json", nil
		}
		raw, err := json.Marshal(body)
		if err != nil {
			return nil, "", &ValidationError{
				baseErr: baseErr{Message: fmt.Sprintf("failed to marshal JSON request body: %v", err), Err: err},
			}
		}
		return raw, "application/json", nil

	default:
		if body == nil {
			return nil, "", nil
		}
		raw, err := json.Marshal(body)
		if err != nil {
			return nil, "", &ValidationError{
				baseErr: baseErr{Message: fmt.Sprintf("failed to marshal JSON request body: %v", err), Err: err},
			}
		}
		return raw, "application/json", nil
	}
}

func parseSuccessResponse(statusCode int, headers http.Header, body []byte) (*RawResponse, error) {
	rawResp := &RawResponse{
		StatusCode: statusCode,
		Headers:    cloneHeaders(headers),
		Body:       body,
	}

	// Tolerate 204 No Content and empty 2xx bodies without JSON parse failures.
	if statusCode == http.StatusNoContent || len(bytes.TrimSpace(body)) == 0 {
		return rawResp, nil
	}

	ct := strings.ToLower(headers.Get("Content-Type"))
	isExplicitNonJSON := ct != "" && !strings.Contains(ct, "json")

	var decoded any
	if err := json.Unmarshal(body, &decoded); err != nil {
		if isExplicitNonJSON {
			rawResp.Data = string(body)
			return rawResp, nil
		}
		// Non-JSON payload on 2xx (e.g., text/html or XML without explicit Content-Type)
		rawResp.Data = string(body)
		return rawResp, nil
	}

	// Reject HTTP 200 {"success": false} — never silently unwrap stale data!
	if obj, ok := decoded.(map[string]any); ok {
		if successVal, exists := obj["success"]; exists {
			if okBool, isBool := successVal.(bool); isBool && !okBool {
				return nil, parseAPIError(statusCode, headers, body)
			}
		}
	}

	rawResp.Data = decoded
	return rawResp, nil
}

func unwrapResponse(raw *RawResponse, unwrapMode string) (any, error) {
	if raw == nil || raw.Data == nil {
		return nil, nil
	}
	if unwrapMode == "data" {
		if obj, ok := raw.Data.(map[string]any); ok {
			if inner, exists := obj["data"]; exists {
				return inner, nil
			}
		}
	}
	return raw.Data, nil
}

func (c *Client) computeBackoff(attempt int, retryAfter *time.Duration) time.Duration {
	const maxDelay = 30 * time.Second
	if retryAfter != nil {
		d := *retryAfter
		if d < 0 {
			d = 0
		}
		if d > maxDelay {
			return maxDelay
		}
		return d
	}

	baseMs := 500.0 * math.Pow(2, float64(attempt-1))
	jitterRatio := rand.Float64()
	if c.jitterFn != nil {
		jitterRatio = c.jitterFn()
	}
	totalMs := baseMs + jitterRatio*250.0
	d := time.Duration(totalMs) * time.Millisecond
	if d > maxDelay {
		return maxDelay
	}
	return d
}

func isRetryableReadStatus(status int, err error) bool {
	if status == http.StatusTooManyRequests {
		var rle *RateLimitError
		if errors.As(err, &rle) {
			return rle.Retryable
		}
		return true
	}
	return status == http.StatusInternalServerError ||
		status == http.StatusBadGateway ||
		status == http.StatusServiceUnavailable ||
		status == http.StatusGatewayTimeout
}

func isRetryableWriteStatus(status int, err error) bool {
	if status == http.StatusTooManyRequests {
		var rle *RateLimitError
		if errors.As(err, &rle) {
			return rle.Retryable
		}
		return true
	}
	return status == http.StatusBadGateway ||
		status == http.StatusServiceUnavailable ||
		status == http.StatusGatewayTimeout
}

func isRetryableTransportError(err error, parentCtx context.Context) bool {
	if parentCtx != nil && parentCtx.Err() != nil {
		return false
	}
	var connErr *ConnectionError
	if errors.As(err, &connErr) {
		return !connErr.RedirectBlocked
	}
	var timeoutErr *TimeoutError
	if errors.As(err, &timeoutErr) {
		return true
	}
	return false
}

func classifyContextError(err error, outcome string) error {
	if errors.Is(err, context.DeadlineExceeded) {
		return &TimeoutError{
			baseErr: baseErr{
				Message: "request timed out",
				Code:    "request_timeout",
				Err:     err,
			},
			Outcome: outcome,
		}
	}
	return &ConnectionError{
		baseErr: baseErr{
			Message: fmt.Sprintf("request canceled: %v", err),
			Code:    "request_canceled",
			Err:     err,
		},
	}
}

func classifyTransportError(err error, parentCtx, attemptCtx context.Context) error {
	if errors.Is(err, errRedirectBlocked) {
		return &ConnectionError{
			baseErr: baseErr{
				Message: errRedirectBlocked.Error(),
				Code:    "redirect_blocked",
				Err:     errRedirectBlocked,
			},
			RedirectBlocked: true,
		}
	}

	if errors.Is(err, context.DeadlineExceeded) || (attemptCtx != nil && errors.Is(attemptCtx.Err(), context.DeadlineExceeded)) {
		return &TimeoutError{
			baseErr: baseErr{
				Message: "request timed out",
				Code:    "request_timeout",
				Err:     err,
			},
			Outcome: "unknown",
		}
	}

	var netErr net.Error
	if errors.As(err, &netErr) && netErr.Timeout() {
		return &TimeoutError{
			baseErr: baseErr{
				Message: fmt.Sprintf("network timeout: %v", err),
				Code:    "request_timeout",
				Err:     err,
			},
			Outcome: "unknown",
		}
	}

	if errors.Is(err, context.Canceled) || (parentCtx != nil && errors.Is(parentCtx.Err(), context.Canceled)) {
		return &ConnectionError{
			baseErr: baseErr{
				Message: "request canceled",
				Code:    "request_canceled",
				Err:     err,
			},
		}
	}

	// Sanitize url.Error message (never includes Authorization headers, just URL/error).
	return &ConnectionError{
		baseErr: baseErr{
			Message: fmt.Sprintf("connection error: %v", err),
			Code:    "connection_error",
			Err:     err,
		},
	}
}
