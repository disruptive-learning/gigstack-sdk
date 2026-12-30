package gigstack_test

import (
	"errors"
	"net/http"
	"strings"
	"testing"
	"time"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func TestWebhooksSchemeAAndSchemeBFromTestVectors(t *testing.T) {
	tv := loadTestVectors(t)
	a := tv.Webhooks.SchemeA
	b := tv.Webhooks.SchemeB

	validClock := gigstack.WithWebhookNow(func() time.Time { return time.Unix(a.ValidNow, 0) })
	expiredClock := gigstack.WithWebhookNow(func() time.Time { return time.Unix(a.ExpiredNow, 0) })
	tolerance := gigstack.WithWebhookTolerance(time.Duration(a.ToleranceSeconds) * time.Second)

	t.Run("Scheme A valid signature (full whsec_ secret)", func(t *testing.T) {
		if err := gigstack.VerifyStandardSignature([]byte(a.Payload), a.WebhookID, a.Timestamp, a.ExpectedSignature, a.Secret, validClock, tolerance); err != nil {
			t.Fatalf("VerifyStandardSignature failed: %v", err)
		}
		if err := gigstack.VerifySignatureMap([]byte(a.Payload), a.Headers, a.Secret, validClock, tolerance); err != nil {
			t.Fatalf("VerifySignatureMap failed: %v", err)
		}
	})

	t.Run("Scheme A fails if whsec_ prefix is stripped (proves full secret is required)", func(t *testing.T) {
		stripped := strings.TrimPrefix(a.Secret, "whsec_")
		err := gigstack.VerifyStandardSignature([]byte(a.Payload), a.WebhookID, a.Timestamp, a.ExpectedSignature, stripped, validClock, tolerance)
		var sigErr *gigstack.WebhookSignatureError
		if !errors.As(err, &sigErr) {
			t.Fatalf("expected *WebhookSignatureError when whsec_ stripped, got %v", err)
		}
	})

	t.Run("Scheme A key rotation header matches both old and rotated secrets", func(t *testing.T) {
		if err := gigstack.VerifyStandardSignature([]byte(a.Payload), a.WebhookID, a.Timestamp, a.RotatedSignatureHeader, a.Secret, validClock, tolerance); err != nil {
			t.Fatalf("VerifyStandardSignature (primary in rotated header): %v", err)
		}
		if err := gigstack.VerifyStandardSignature([]byte(a.Payload), a.WebhookID, a.Timestamp, a.RotatedSignatureHeader, a.RotatedSecret, validClock, tolerance); err != nil {
			t.Fatalf("VerifyStandardSignature (rotated secret): %v", err)
		}
	})

	t.Run("Scheme A rejects invalid signature and replay-expired timestamp", func(t *testing.T) {
		err := gigstack.VerifyStandardSignature([]byte(a.Payload), a.WebhookID, a.Timestamp, a.InvalidSignature, a.Secret, validClock, tolerance)
		var sigErr *gigstack.WebhookSignatureError
		if !errors.As(err, &sigErr) {
			t.Fatalf("expected *WebhookSignatureError on invalid sig, got %v", err)
		}

		err = gigstack.VerifyStandardSignature([]byte(a.Payload), a.WebhookID, a.Timestamp, a.ExpectedSignature, a.Secret, expiredClock, tolerance)
		if !errors.As(err, &sigErr) {
			t.Fatalf("expected *WebhookSignatureError on expired timestamp, got %v", err)
		}

		// Tolerance 0 disables timestamp check.
		if err := gigstack.VerifyStandardSignature([]byte(a.Payload), a.WebhookID, a.Timestamp, a.ExpectedSignature, a.Secret, expiredClock, gigstack.WithWebhookTolerance(0)); err != nil {
			t.Fatalf("expected success when tolerance=0, got %v", err)
		}
	})

	t.Run("Scheme A ConstructEvent with case-insensitive headers", func(t *testing.T) {
		headers := http.Header{}
		headers["webhook-id"] = []string{a.WebhookID}
		headers["webhook-timestamp"] = []string{a.Timestamp}
		headers["webhook-signature"] = []string{a.ExpectedSignature}

		ev, err := gigstack.ConstructEvent([]byte(a.Payload), headers, a.Secret, validClock, tolerance)
		if err != nil {
			t.Fatalf("ConstructEvent: %v", err)
		}
		if ev.ID != "log_1--wh_1" || ev.EventName() != "invoice.created" || ev.Livemode {
			t.Errorf("unexpected event: %+v", ev)
		}
	})

	t.Run("Scheme B legacy X-Gigstack-Signature valid and invalid", func(t *testing.T) {
		if err := gigstack.VerifyLegacySignature([]byte(b.Payload), b.ExpectedSignature, b.Secret); err != nil {
			t.Fatalf("VerifyLegacySignature failed: %v", err)
		}
		if err := gigstack.VerifySignatureMap([]byte(b.Payload), b.Headers, b.Secret); err != nil {
			t.Fatalf("VerifySignatureMap (Scheme B) failed: %v", err)
		}

		headers := http.Header{}
		for k, v := range b.Headers {
			headers.Set(k, v)
		}
		ev, err := gigstack.ConstructEvent([]byte(b.Payload), headers, b.Secret)
		if err != nil {
			t.Fatalf("ConstructEvent (Scheme B): %v", err)
		}
		if ev.ID != "evt_0123456789abcdef" || ev.EventName() != "sat.invoice.synced" {
			t.Errorf("unexpected legacy event: %+v", ev)
		}

		err = gigstack.VerifyLegacySignature([]byte(b.Payload), b.InvalidSignature, b.Secret)
		var sigErr *gigstack.WebhookSignatureError
		if !errors.As(err, &sigErr) {
			t.Fatalf("expected *WebhookSignatureError on invalid legacy sig, got %v", err)
		}
	})

	t.Run("Missing headers returns *WebhookSignatureError", func(t *testing.T) {
		err := gigstack.VerifySignature([]byte(a.Payload), http.Header{}, a.Secret)
		var sigErr *gigstack.WebhookSignatureError
		if !errors.As(err, &sigErr) {
			t.Fatalf("expected *WebhookSignatureError, got %v", err)
		}
	})
}
