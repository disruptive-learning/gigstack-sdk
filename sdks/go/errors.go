package gigstack

import (
	"encoding/json"
	"fmt"
	"net/http"
	"strconv"
	"strings"
	"time"
)

// nonTransientQuotaCodes lists HTTP 429 error codes representing business
// quotas that cannot be resolved by retrying.
var nonTransientQuotaCodes = map[string]bool{
	"credit_limit":         true,
	"test_stamp_limit":     true,
	"daily_limit_exceeded": true,
}

// Error is the base error returned by the gigstack SDK.
// All typed SDK errors wrap *Error so callers can inspect common metadata via
// errors.As(err, &baseErr) as well as concrete types like *NotFoundError.
type Error struct {
	Message    string
	StatusCode int
	Code       string
	Details    any
	RawBody    string
	Headers    http.Header
	RequestID  string
	Err        error
}

// Error implements the error interface. It never includes API keys.
func (e *Error) Error() string {
	if e == nil {
		return "<nil>"
	}
	var parts []string
	if e.StatusCode > 0 {
		parts = append(parts, fmt.Sprintf("status %d", e.StatusCode))
	}
	if e.Code != "" {
		parts = append(parts, e.Code)
	}
	prefix := "gigstack"
	if len(parts) > 0 {
		prefix = fmt.Sprintf("gigstack (%s)", strings.Join(parts, ", "))
	}
	if e.Message != "" {
		return fmt.Sprintf("%s: %s", prefix, e.Message)
	}
	if e.Err != nil {
		return fmt.Sprintf("%s: %v", prefix, e.Err)
	}
	return prefix + ": request failed"
}

// Unwrap returns the underlying cause, if any.
func (e *Error) Unwrap() error {
	if e == nil {
		return nil
	}
	return e.Err
}

// baseErr holds the shared error metadata embedded by value in every typed
// SDK error. Using a distinct defined type (rather than embedding Error
// directly) prevents the embedded field name from shadowing the Error() method
// while promoting all exported fields and allowing zero-copy conversion to *Error.
type baseErr Error

// Error implements the error interface on baseErr so all embedding error types
// automatically satisfy error.
func (b *baseErr) Error() string {
	return (*Error)(b).Error()
}

// AuthenticationError indicates HTTP 401 or a missing API key on an authenticated endpoint.
type AuthenticationError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *AuthenticationError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// PermissionError indicates HTTP 403 (revoked key, plan gate, livemode mismatch, or missing Connect entitlement).
type PermissionError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *PermissionError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// NotFoundError indicates HTTP 404.
type NotFoundError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *NotFoundError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// ValidationError indicates HTTP 400, HTTP 422, or client-side request validation failure.
type ValidationError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *ValidationError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// ConflictError indicates HTTP 409 (stale expected_generation/revision, duplicate claim, cost mismatch).
type ConflictError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *ConflictError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// LockedError indicates HTTP 423 (frozen team or pending deletion).
type LockedError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *LockedError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// RateLimitError indicates HTTP 429.
// Retryable is false when the server returns a non-transient business quota code
// such as credit_limit, test_stamp_limit, or daily_limit_exceeded.
type RateLimitError struct {
	baseErr
	RetryAfter *time.Duration
	Retryable  bool
}

// Unwrap exposes the underlying *Error for errors.As.
func (e *RateLimitError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// APIError indicates server-side HTTP 5xx errors, HTTP 410/412/413/428,
// HTTP 200 responses with {"success": false}, or other unexpected API errors.
type APIError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *APIError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// TimeoutError indicates a client-side request timeout.
// Outcome is "not_received" when the deadline expired before sending, or "unknown"
// when the request may have been processed by the server.
type TimeoutError struct {
	baseErr
	Outcome string
}

// Unwrap exposes the underlying *Error for errors.As.
func (e *TimeoutError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// ConnectionError indicates a network, DNS, TLS, or blocked HTTP redirect failure.
type ConnectionError struct {
	baseErr
	RedirectBlocked bool
}

// Unwrap exposes the underlying *Error for errors.As.
func (e *ConnectionError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// WebhookSignatureError indicates missing headers, an invalid HMAC signature,
// or a timestamp outside the allowed replay tolerance window.
type WebhookSignatureError struct{ baseErr }

// Unwrap exposes the underlying *Error for errors.As.
func (e *WebhookSignatureError) Unwrap() error {
	if e == nil {
		return nil
	}
	return (*Error)(&e.baseErr)
}

// parseAPIError normalizes all five gigstack API v2 JSON wire error shapes
// (plus non-JSON fallbacks) into the typed error hierarchy.
func parseAPIError(statusCode int, headers http.Header, body []byte) error {
	rawBody := string(body)
	base := &Error{
		StatusCode: statusCode,
		RawBody:    rawBody,
		Headers:    cloneHeaders(headers),
		RequestID:  extractRequestID(headers),
	}

	var parsed map[string]any
	if len(body) > 0 && json.Unmarshal(body, &parsed) == nil && parsed != nil {
		extractWireErrorFields(parsed, base)
	} else {
		trimmed := strings.TrimSpace(rawBody)
		if trimmed != "" {
			if len(trimmed) > 512 {
				base.Message = trimmed[:512]
			} else {
				base.Message = trimmed
			}
		}
	}

	if base.Message == "" {
		if statusText := http.StatusText(statusCode); statusText != "" {
			base.Message = statusText
		} else {
			base.Message = "API request failed"
		}
	}

	b := baseErr(*base)
	switch statusCode {
	case http.StatusUnauthorized:
		return &AuthenticationError{baseErr: b}
	case http.StatusForbidden:
		return &PermissionError{baseErr: b}
	case http.StatusNotFound:
		return &NotFoundError{baseErr: b}
	case http.StatusBadRequest, http.StatusUnprocessableEntity:
		return &ValidationError{baseErr: b}
	case http.StatusConflict:
		return &ConflictError{baseErr: b}
	case http.StatusLocked:
		return &LockedError{baseErr: b}
	case http.StatusTooManyRequests:
		retryAfter := parseRetryAfter(headers)
		return &RateLimitError{
			baseErr:    b,
			RetryAfter: retryAfter,
			Retryable:  !nonTransientQuotaCodes[base.Code],
		}
	default:
		return &APIError{baseErr: b}
	}
}

// extractWireErrorFields handles all 5 documented gigstack API v2 error shapes:
//  1. Standardized: {"success": false, "error": {"code", "message", "details"}}
//  2. Auth / Gateway: {"message", "error"?: string, "error_description"?: string} or {"code": 401, "message": "..."}
//  3. Legacy / Draft validator: {"message": "...", "errors": [...]} or {"message": ["..."]}
//  4. CFDI / PAC stamping: {"message": {"error": "...", "code": "CFDI40143"}}
//  5. Simple string / cost rejection: {"error": "Files not found"} or {"error": "cost_mismatch", "message": "...", "data": {...}}
func extractWireErrorFields(parsed map[string]any, base *Error) {
	// Shape 1: {"error": {"code": "...", "message": "...", "details": ...}}
	if errObj, ok := parsed["error"].(map[string]any); ok {
		if code, ok := errObj["code"].(string); ok {
			base.Code = code
		}
		if msg, ok := errObj["message"].(string); ok {
			base.Message = msg
		}
		if details, exists := errObj["details"]; exists {
			base.Details = details
		}
		if base.Message != "" || base.Code != "" {
			return
		}
	}

	// Shape 4: {"message": {"error": "...", "code": "CFDI40143"}}
	if msgObj, ok := parsed["message"].(map[string]any); ok {
		if code, ok := msgObj["code"].(string); ok {
			base.Code = code
		}
		if msg, ok := msgObj["error"].(string); ok {
			base.Message = msg
		} else if msg, ok := msgObj["message"].(string); ok {
			base.Message = msg
		}
		base.Details = msgObj
		return
	}

	// Shape 3b: {"message": ["field x is required", ...]}
	if msgArr, ok := parsed["message"].([]any); ok {
		parts := make([]string, 0, len(msgArr))
		for _, item := range msgArr {
			if s, ok := item.(string); ok && s != "" {
				parts = append(parts, s)
			} else if item != nil {
				parts = append(parts, fmt.Sprint(item))
			}
		}
		base.Details = msgArr
		if len(parts) > 0 {
			base.Message = strings.Join(parts, "; ")
		}
		if errStr, ok := parsed["error"].(string); ok && isCodeLike(errStr) {
			base.Code = errStr
		}
		return
	}

	// Shape 3a: {"message": "Invalid body", "errors": [...]}
	if errsArr, ok := parsed["errors"].([]any); ok {
		base.Details = errsArr
		if msg, ok := parsed["message"].(string); ok && msg != "" {
			base.Message = msg
		} else {
			base.Message = formatValidationErrors(errsArr)
		}
		if errStr, ok := parsed["error"].(string); ok && isCodeLike(errStr) {
			base.Code = errStr
		}
		return
	}

	// Shapes 2 & 5: string "message", string "error", "error_description", numeric/string "code", optional "data"
	if msg, ok := parsed["message"].(string); ok && msg != "" {
		base.Message = msg
	}
	if desc, ok := parsed["error_description"].(string); ok && desc != "" {
		if base.Message == "" {
			base.Message = desc
		} else if base.Details == nil {
			base.Details = desc
		}
	}
	if errStr, ok := parsed["error"].(string); ok && errStr != "" {
		if isCodeLike(errStr) {
			base.Code = errStr
			if base.Message == "" {
				base.Message = errStr
			}
		} else {
			if base.Message == "" {
				base.Message = errStr
			}
		}
	}
	if base.Code == "" {
		if codeStr, ok := parsed["code"].(string); ok && codeStr != "" {
			base.Code = codeStr
		}
	}
	if base.Details == nil {
		if data, exists := parsed["data"]; exists && data != nil {
			base.Details = data
		}
	}
}

func isCodeLike(s string) bool {
	if s == "" || strings.ContainsAny(s, " \t\r\n") {
		return false
	}
	for _, r := range s {
		if (r >= 'a' && r <= 'z') || (r >= 'A' && r <= 'Z') || (r >= '0' && r <= '9') || r == '_' || r == '-' || r == '.' {
			continue
		}
		return false
	}
	return true
}

func formatValidationErrors(errs []any) string {
	parts := make([]string, 0, len(errs))
	for _, item := range errs {
		if m, ok := item.(map[string]any); ok {
			p, _ := m["path"].(string)
			msg, _ := m["message"].(string)
			if p != "" && msg != "" {
				parts = append(parts, p+": "+msg)
			} else if msg != "" {
				parts = append(parts, msg)
			}
		} else if item != nil {
			parts = append(parts, fmt.Sprint(item))
		}
	}
	return strings.Join(parts, "; ")
}

func extractRequestID(headers http.Header) string {
	if headers == nil {
		return ""
	}
	for _, key := range []string{"X-Request-Id", "X-Request-ID", "Request-Id", "X-Cloud-Trace-Context"} {
		if v := strings.TrimSpace(headers.Get(key)); v != "" {
			return v
		}
	}
	return ""
}

func cloneHeaders(h http.Header) http.Header {
	if h == nil {
		return nil
	}
	return h.Clone()
}

// parseRetryAfter parses an HTTP Retry-After header (delta-seconds or HTTP-date).
func parseRetryAfter(headers http.Header) *time.Duration {
	if headers == nil {
		return nil
	}
	raw := strings.TrimSpace(headers.Get("Retry-After"))
	if raw == "" {
		return nil
	}
	if secs, err := strconv.Atoi(raw); err == nil {
		if secs < 0 {
			secs = 0
		}
		d := time.Duration(secs) * time.Second
		return &d
	}
	if t, err := http.ParseTime(raw); err == nil {
		d := time.Until(t)
		if d < 0 {
			d = 0
		}
		return &d
	}
	return nil
}
