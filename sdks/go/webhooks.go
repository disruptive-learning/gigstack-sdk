package gigstack

import (
	"crypto/hmac"
	"crypto/sha256"
	"crypto/subtle"
	"encoding/base64"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"net/http"
	"strconv"
	"strings"
	"time"
)

// DefaultWebhookTolerance is the default maximum allowed clock skew (300 seconds)
// when verifying Scheme A (standard) webhook timestamps.
const DefaultWebhookTolerance = 300 * time.Second

type webhookVerifyConfig struct {
	tolerance    time.Duration
	toleranceSet bool
	nowFn        func() time.Time
}

// WebhookVerifyOption configures webhook signature verification.
type WebhookVerifyOption func(*webhookVerifyConfig)

// WithWebhookTolerance sets the allowed timestamp replay window.
// Passing 0 disables timestamp replay verification.
func WithWebhookTolerance(d time.Duration) WebhookVerifyOption {
	return func(c *webhookVerifyConfig) {
		c.tolerance = d
		c.toleranceSet = true
	}
}

// WithWebhookNow overrides the clock used during timestamp replay verification.
func WithWebhookNow(fn func() time.Time) WebhookVerifyOption {
	return func(c *webhookVerifyConfig) {
		c.nowFn = fn
	}
}

// WebhookEvent represents a parsed gigstack webhook payload (supporting both v2 and v1/legacy shapes).
type WebhookEvent struct {
	ID        string         `json:"id,omitempty"`
	Type      string         `json:"type,omitempty"`
	Event     string         `json:"event,omitempty"`
	Created   int64          `json:"created,omitempty"`
	CreatedAt int64          `json:"created_at,omitempty"`
	Livemode  bool           `json:"livemode,omitempty"`
	Team      string         `json:"team,omitempty"`
	Webhook   string         `json:"webhook,omitempty"`
	Data      map[string]any `json:"data,omitempty"`
	Raw       Object         `json:"-"`
}

// EventName returns the canonical event name (Type for v2 payloads, Event for v1/SAT payloads).
func (e *WebhookEvent) EventName() string {
	if e == nil {
		return ""
	}
	if e.Type != "" {
		return e.Type
	}
	return e.Event
}

// VerifySignature verifies a gigstack webhook request, auto-detecting Scheme A
// (Webhook-Id / Webhook-Timestamp / Webhook-Signature) first and falling back
// to Scheme B (X-Gigstack-Signature).
func VerifySignature(payload []byte, headers http.Header, secret string, opts ...WebhookVerifyOption) error {
	if headers == nil {
		return newWebhookSigError("missing webhook headers")
	}

	webhookID := getHeaderCaseInsensitive(headers, "Webhook-Id")
	timestamp := getHeaderCaseInsensitive(headers, "Webhook-Timestamp")
	signature := getHeaderCaseInsensitive(headers, "Webhook-Signature")

	if webhookID != "" || timestamp != "" || signature != "" {
		return VerifyStandardSignature(payload, webhookID, timestamp, signature, secret, opts...)
	}

	legacySig := getHeaderCaseInsensitive(headers, "X-Gigstack-Signature")
	if legacySig != "" {
		return VerifyLegacySignature(payload, legacySig, secret)
	}

	return newWebhookSigError("missing webhook signature headers (expected Webhook-Id/Webhook-Timestamp/Webhook-Signature or X-Gigstack-Signature)")
}

// VerifySignatureMap is a convenience wrapper around VerifySignature accepting a map[string]string.
func VerifySignatureMap(payload []byte, headers map[string]string, secret string, opts ...WebhookVerifyOption) error {
	h := make(http.Header, len(headers))
	for k, v := range headers {
		h.Set(k, v)
	}
	return VerifySignature(payload, h, secret, opts...)
}

// VerifyStandardSignature verifies Scheme A (Svix-style) webhook signatures.
//
// IMPORTANT: The HMAC-SHA256 key is the COMPLETE UTF-8 secret string including
// the "whsec_" prefix — it must NOT be stripped or base64-decoded.
func VerifyStandardSignature(payload []byte, webhookID, timestamp, signatureHeader, secret string, opts ...WebhookVerifyOption) error {
	if secret == "" {
		return newWebhookSigError("webhook signing secret is required")
	}
	if webhookID == "" || timestamp == "" || signatureHeader == "" {
		return newWebhookSigError("missing required standard webhook headers (Webhook-Id, Webhook-Timestamp, Webhook-Signature)")
	}

	cfg := webhookVerifyConfig{
		tolerance: DefaultWebhookTolerance,
		nowFn:     time.Now,
	}
	for _, opt := range opts {
		if opt != nil {
			opt(&cfg)
		}
	}

	ts, err := strconv.ParseInt(strings.TrimSpace(timestamp), 10, 64)
	if err != nil {
		return newWebhookSigError("invalid Webhook-Timestamp header")
	}

	if cfg.tolerance > 0 {
		now := cfg.nowFn().Unix()
		diff := now - ts
		if diff < 0 {
			diff = -diff
		}
		if diff > int64(cfg.tolerance/time.Second) {
			return newWebhookSigError(fmt.Sprintf("webhook timestamp outside tolerance (%ds)", int64(cfg.tolerance/time.Second)))
		}
	}

	// Sign "${webhookId}.${timestamp}.${rawBody}" with the COMPLETE UTF-8 secret string.
	mac := hmac.New(sha256.New, []byte(secret))
	mac.Write([]byte(webhookID))
	mac.Write([]byte("."))
	mac.Write([]byte(strings.TrimSpace(timestamp)))
	mac.Write([]byte("."))
	mac.Write(payload)
	expected := base64.StdEncoding.EncodeToString(mac.Sum(nil))
	expectedBytes := []byte(expected)

	tokens := strings.Fields(signatureHeader)
	matched := false
	for _, tok := range tokens {
		if !strings.HasPrefix(tok, "v1,") {
			continue
		}
		candidate := []byte(tok[3:])
		if len(candidate) == len(expectedBytes) && subtle.ConstantTimeCompare(candidate, expectedBytes) == 1 {
			matched = true
		}
	}

	if !matched {
		return newWebhookSigError("invalid standard webhook signature")
	}
	return nil
}

// VerifyLegacySignature verifies Scheme B (X-Gigstack-Signature: sha256=<hex>)
// used by legacy SAT and batch completion webhook events.
func VerifyLegacySignature(payload []byte, signatureHeader, secret string) error {
	if secret == "" {
		return newWebhookSigError("webhook signing secret is required")
	}
	sig := strings.TrimSpace(signatureHeader)
	if sig == "" || !strings.HasPrefix(sig, "sha256=") {
		return newWebhookSigError("invalid or missing X-Gigstack-Signature header (expected sha256=<hex>)")
	}

	mac := hmac.New(sha256.New, []byte(secret))
	mac.Write(payload)
	expected := "sha256=" + hex.EncodeToString(mac.Sum(nil))

	if len(sig) != len(expected) || subtle.ConstantTimeCompare([]byte(sig), []byte(expected)) != 1 {
		return newWebhookSigError("invalid legacy webhook signature")
	}
	return nil
}

// ConstructEvent verifies the webhook signature and parses the JSON payload into a WebhookEvent.
func ConstructEvent(payload []byte, headers http.Header, secret string, opts ...WebhookVerifyOption) (*WebhookEvent, error) {
	if err := VerifySignature(payload, headers, secret, opts...); err != nil {
		return nil, err
	}

	var event WebhookEvent
	if err := json.Unmarshal(payload, &event); err != nil {
		return nil, &WebhookSignatureError{
			baseErr: baseErr{
				Message: fmt.Sprintf("invalid webhook JSON payload: %v", err),
				Code:    "invalid_webhook_payload",
				Err:     err,
			},
		}
	}

	var raw Object
	if err := json.Unmarshal(payload, &raw); err == nil {
		event.Raw = raw
	}
	return &event, nil
}

func newWebhookSigError(msg string) *WebhookSignatureError {
	return &WebhookSignatureError{
		baseErr: baseErr{
			Message: msg,
			Code:    "invalid_webhook_signature",
		},
	}
}

func getHeaderCaseInsensitive(headers http.Header, name string) string {
	if v := headers.Get(name); v != "" {
		return v
	}
	for k, vals := range headers {
		if strings.EqualFold(k, name) && len(vals) > 0 {
			return vals[0]
		}
	}
	return ""
}
