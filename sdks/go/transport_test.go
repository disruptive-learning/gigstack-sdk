package gigstack_test

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

type testVectors struct {
	Webhooks struct {
		SchemeA struct {
			Secret                 string            `json:"secret"`
			RotatedSecret          string            `json:"rotated_secret"`
			WebhookID              string            `json:"webhook_id"`
			Timestamp              string            `json:"timestamp"`
			TimestampInt           int64             `json:"timestamp_int"`
			Payload                string            `json:"payload"`
			ExpectedSignature      string            `json:"expected_signature"`
			RotatedSignatureHeader string            `json:"rotated_signature_header"`
			Headers                map[string]string `json:"headers"`
			InvalidSignature       string            `json:"invalid_signature"`
			ExpiredNow             int64             `json:"expired_now"`
			ValidNow               int64             `json:"valid_now"`
			ToleranceSeconds       int64             `json:"tolerance_seconds"`
		} `json:"scheme_a_standard"`
		SchemeB struct {
			Secret            string            `json:"secret"`
			Payload           string            `json:"payload"`
			ExpectedSignature string            `json:"expected_signature"`
			Headers           map[string]string `json:"headers"`
			InvalidSignature  string            `json:"invalid_signature"`
		} `json:"scheme_b_legacy"`
	} `json:"webhooks"`
	ErrorShapes []struct {
		Name                    string         `json:"name"`
		Status                  int            `json:"status"`
		Body                    map[string]any `json:"body"`
		ExpectedClass           string         `json:"expected_class"`
		ExpectedCode            *string        `json:"expected_code"`
		ExpectedMessageContains string         `json:"expected_message_contains"`
		ExpectedRetryable       *bool          `json:"expected_retryable"`
	} `json:"error_shapes"`
	Security struct {
		InvalidPathParams      []string `json:"invalid_path_params"`
		InvalidBaseURLs        []string `json:"invalid_base_urls"`
		ValidBaseURLs          []string `json:"valid_base_urls"`
		InvalidIdempotencyKeys []string `json:"invalid_idempotency_keys"`
		ValidIdempotencyKeys   []string `json:"valid_idempotency_keys"`
	} `json:"security"`
}

func loadTestVectors(t *testing.T) testVectors {
	t.Helper()
	raw, err := os.ReadFile(filepath.Join("..", "..", "spec", "test-vectors.json"))
	if err != nil {
		t.Fatalf("read spec/test-vectors.json: %v", err)
	}
	var tv testVectors
	if err := json.Unmarshal(raw, &tv); err != nil {
		t.Fatalf("parse spec/test-vectors.json: %v", err)
	}
	return tv
}

func TestBaseURLValidation(t *testing.T) {
	tv := loadTestVectors(t)

	for _, bad := range tv.Security.InvalidBaseURLs {
		c, err := gigstack.NewClient(gigstack.WithBaseURL(bad))
		if err == nil {
			t.Errorf("NewClient(%q) succeeded, expected *ValidationError (got %v)", bad, c)
			continue
		}
		var valErr *gigstack.ValidationError
		if !errors.As(err, &valErr) {
			t.Errorf("NewClient(%q) error type = %T, want *ValidationError", bad, err)
		}
	}

	for _, good := range tv.Security.ValidBaseURLs {
		c, err := gigstack.NewClient(gigstack.WithBaseURL(good + "/"))
		if err != nil {
			t.Errorf("NewClient(%q) unexpected error: %v", good, err)
			continue
		}
		if strings.HasSuffix(c.BaseURL(), "/") {
			t.Errorf("BaseURL %q should strip trailing slash", c.BaseURL())
		}
	}
}

func TestEnvFallbacksAndNoAPIKeyLeak(t *testing.T) {
	secret := "gs_test_super_secret_token_987654321"
	t.Setenv("GIGSTACK_API_KEY", secret)
	t.Setenv("GIGSTACK_BASE_URL", "http://localhost:8080/v2")
	t.Setenv("GIGSTACK_TEAM", "team_env_1")

	var gotAuth, gotTeam, gotUA string
	client, err := gigstack.NewClient(
		gigstack.WithHTTPClient(&http.Client{
			Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
				gotAuth = r.Header.Get("Authorization")
				gotTeam = r.URL.Query().Get("team")
				gotUA = r.Header.Get("User-Agent")
				return &http.Response{
					StatusCode: http.StatusOK,
					Header:     http.Header{"Content-Type": []string{"application/json"}},
					Body:       io.NopCloser(strings.NewReader(`{"success":true,"data":{"id":"cli_1"}}`)),
				}, nil
			}),
		}),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	if strings.Contains(client.String(), secret) || strings.Contains(client.GoString(), secret) {
		t.Fatalf("client String/GoString leaked API key!")
	}

	_, err = client.Clients.Retrieve(context.Background(), "cli_1")
	if err != nil {
		t.Fatalf("Clients.Retrieve: %v", err)
	}
	if gotAuth != "Bearer "+secret {
		t.Errorf("Authorization = %q, want Bearer env key", gotAuth)
	}
	if gotTeam != "team_env_1" {
		t.Errorf("team = %q, want team_env_1", gotTeam)
	}
	if gotUA != "gigstack-sdk-go/0.1.0" {
		t.Errorf("User-Agent = %q, want gigstack-sdk-go/0.1.0", gotUA)
	}
}

func TestPathParamTraversalGuard(t *testing.T) {
	tv := loadTestVectors(t)
	called := false
	client, err := gigstack.NewClient(
		gigstack.WithAPIKey("test_key"),
		gigstack.WithHTTPClient(&http.Client{
			Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
				called = true
				return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(`{}`))}, nil
			}),
		}),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	for _, bad := range tv.Security.InvalidPathParams {
		called = false
		_, err := client.Clients.Retrieve(context.Background(), bad)
		if err == nil {
			t.Errorf("Retrieve(%q) succeeded, expected *ValidationError", bad)
			continue
		}
		var valErr *gigstack.ValidationError
		if !errors.As(err, &valErr) {
			t.Errorf("Retrieve(%q) error = %T, want *ValidationError", bad, err)
		}
		if called {
			t.Errorf("Retrieve(%q) must fail before hitting transport", bad)
		}
	}
}

func TestRedirectsAreBlocked(t *testing.T) {
	leakedAuth := false
	targetServer := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("Authorization") != "" {
			leakedAuth = true
		}
		w.WriteHeader(http.StatusOK)
	}))
	defer targetServer.Close()

	redirectCalls := 0
	apiServer := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		redirectCalls++
		http.Redirect(w, r, targetServer.URL+"/steal", http.StatusFound)
	}))
	defer apiServer.Close()

	client, err := gigstack.NewClient(
		gigstack.WithAPIKey("secret_bearer_token"),
		gigstack.WithBaseURL(apiServer.URL+"/v2"),
		gigstack.WithMaxRetries(2),
		gigstack.WithSleep(func(context.Context, time.Duration) error { return nil }),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	_, err = client.Clients.Retrieve(context.Background(), "cli_1")
	if err == nil {
		t.Fatal("expected *ConnectionError on HTTP redirect")
	}
	var connErr *gigstack.ConnectionError
	if !errors.As(err, &connErr) {
		t.Fatalf("expected *ConnectionError, got %T (%v)", err, err)
	}
	if !connErr.RedirectBlocked {
		t.Errorf("expected RedirectBlocked=true")
	}
	if leakedAuth {
		t.Errorf("Authorization header leaked across redirect!")
	}
	if redirectCalls != 1 {
		t.Errorf("blocked redirects must not be retried, got %d attempts", redirectCalls)
	}
}

func TestIdempotencyKeyAndTeamConflictValidation(t *testing.T) {
	tv := loadTestVectors(t)
	var lastIdem string
	client, err := gigstack.NewClient(
		gigstack.WithAPIKey("test_key"),
		gigstack.WithTeam("team_default"),
		gigstack.WithHTTPClient(&http.Client{
			Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
				lastIdem = r.Header.Get("Idempotency-Key")
				return &http.Response{
					StatusCode: 200,
					Header:     http.Header{"Content-Type": []string{"application/json"}},
					Body:       io.NopCloser(strings.NewReader(`{"success":true,"data":{"ok":true}}`)),
				}, nil
			}),
		}),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	for _, bad := range tv.Security.InvalidIdempotencyKeys {
		_, err := client.Invoices.CreateIncome(context.Background(), gigstack.Params{"a": 1}, gigstack.WithIdempotencyKey(bad))
		var valErr *gigstack.ValidationError
		if !errors.As(err, &valErr) {
			t.Errorf("IdempotencyKey %q: expected *ValidationError, got %v", bad, err)
		}
	}
	for _, good := range tv.Security.ValidIdempotencyKeys {
		_, err := client.Invoices.CreateIncome(context.Background(), gigstack.Params{"a": 1}, gigstack.WithIdempotencyKey(good))
		if err != nil {
			t.Errorf("IdempotencyKey %q: unexpected error %v", good, err)
		}
		if lastIdem != good {
			t.Errorf("sent Idempotency-Key = %q, want %q", lastIdem, good)
		}
	}

	// Conflicting team in WithRequestTeam vs query param -> *ValidationError.
	_, err = client.Clients.List(context.Background(), gigstack.Params{"team": "team_other"}, gigstack.WithRequestTeam("team_override"))
	var valErr *gigstack.ValidationError
	if !errors.As(err, &valErr) {
		t.Errorf("expected *ValidationError on conflicting team option vs query, got %v", err)
	}

	// Conflicting team in client default vs body -> *ValidationError.
	_, err = client.Clients.Create(context.Background(), gigstack.Params{"name": "Acme", "team": "team_other"})
	if !errors.As(err, &valErr) {
		t.Errorf("expected *ValidationError on conflicting default team vs body, got %v", err)
	}

	// Protected headers (X-Gigstack-Client, User-Agent, Authorization) cannot be overridden.
	var capturedHeaders http.Header
	client2, _ := gigstack.NewClient(
		gigstack.WithAPIKey("real_key"),
		gigstack.WithHeaders(map[string]string{
			"X-Gigstack-Client": "mcp",
			"User-Agent":        "spoofed/1.0",
			"Authorization":     "Bearer spoofed",
			"X-Custom":          "ok",
		}),
		gigstack.WithHTTPClient(&http.Client{
			Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
				capturedHeaders = r.Header.Clone()
				return &http.Response{StatusCode: 200, Body: io.NopCloser(strings.NewReader(`{"success":true,"data":{}}`))}, nil
			}),
		}),
	)
	if _, err := client2.Clients.Retrieve(context.Background(), "cli_1"); err != nil {
		t.Fatalf("Retrieve: %v", err)
	}
	if capturedHeaders.Get("X-Gigstack-Client") != "" {
		t.Errorf("X-Gigstack-Client must never be sent")
	}
	if capturedHeaders.Get("User-Agent") != gigstack.UserAgent {
		t.Errorf("User-Agent = %q, want %q", capturedHeaders.Get("User-Agent"), gigstack.UserAgent)
	}
	if capturedHeaders.Get("Authorization") != "Bearer real_key" {
		t.Errorf("Authorization was overridden: %q", capturedHeaders.Get("Authorization"))
	}
	if capturedHeaders.Get("X-Custom") != "ok" {
		t.Errorf("custom header X-Custom missing")
	}
}

func TestSafeRetriesWithInjectableSleeper(t *testing.T) {
	t.Run("GET retries transient 503 and 429 honoring Retry-After", func(t *testing.T) {
		attempts := 0
		var sleeps []time.Duration
		client, err := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithMaxRetries(2),
			gigstack.WithSleep(func(_ context.Context, d time.Duration) error {
				sleeps = append(sleeps, d)
				return nil
			}),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					attempts++
					if attempts == 1 {
						return &http.Response{
							StatusCode: http.StatusTooManyRequests,
							Header:     http.Header{"Retry-After": []string{"2"}, "Content-Type": []string{"application/json"}},
							Body:       io.NopCloser(strings.NewReader(`{"success":false,"error":{"code":"rate_limit_exceeded","message":"Slow down"}}`)),
						}, nil
					}
					if attempts == 2 {
						return &http.Response{
							StatusCode: http.StatusServiceUnavailable,
							Header:     http.Header{"Content-Type": []string{"application/json"}},
							Body:       io.NopCloser(strings.NewReader(`{"success":false,"error":{"code":"service_unavailable","message":"Try again"}}`)),
						}, nil
					}
					return &http.Response{
						StatusCode: http.StatusOK,
						Header:     http.Header{"Content-Type": []string{"application/json"}},
						Body:       io.NopCloser(strings.NewReader(`{"success":true,"data":{"id":"cli_ok"}}`)),
					}, nil
				}),
			}),
		)
		if err != nil {
			t.Fatalf("NewClient: %v", err)
		}

		res, err := client.Clients.Retrieve(context.Background(), "cli_ok")
		if err != nil {
			t.Fatalf("expected eventual success, got: %v", err)
		}
		obj, _ := gigstack.AsObject(res)
		if obj.String("id") != "cli_ok" {
			t.Errorf("unexpected result: %#v", res)
		}
		if attempts != 3 {
			t.Errorf("attempts = %d, want 3", attempts)
		}
		if len(sleeps) != 2 || sleeps[0] != 2*time.Second || sleeps[1] < 1000*time.Millisecond {
			t.Errorf("unexpected sleep schedule: %v", sleeps)
		}
	})

	t.Run("GET skips retry on non-transient 429 quota codes", func(t *testing.T) {
		for _, code := range []string{"credit_limit", "test_stamp_limit", "daily_limit_exceeded"} {
			attempts := 0
			client, _ := gigstack.NewClient(
				gigstack.WithAPIKey("test_key"),
				gigstack.WithMaxRetries(3),
				gigstack.WithSleep(func(context.Context, time.Duration) error { return nil }),
				gigstack.WithHTTPClient(&http.Client{
					Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
						attempts++
						body := `{"success":false,"error":{"code":"` + code + `","message":"Quota reached"}}`
						return &http.Response{
							StatusCode: http.StatusTooManyRequests,
							Header:     http.Header{"Content-Type": []string{"application/json"}},
							Body:       io.NopCloser(strings.NewReader(body)),
						}, nil
					}),
				}),
			)
			_, err := client.Clients.Retrieve(context.Background(), "cli_1")
			var rle *gigstack.RateLimitError
			if !errors.As(err, &rle) {
				t.Fatalf("%s: expected *RateLimitError, got %v", code, err)
			}
			if rle.Retryable {
				t.Errorf("%s: expected Retryable=false", code)
			}
			if attempts != 1 {
				t.Errorf("%s: attempts = %d, want 1 (must not retry non-transient quota)", code, attempts)
			}
		}
	})

	t.Run("POST never retried by default, only when WithRetryWrites AND WithIdempotencyKey", func(t *testing.T) {
		makeClient := func(attempts *int) *gigstack.Client {
			c, _ := gigstack.NewClient(
				gigstack.WithAPIKey("test_key"),
				gigstack.WithMaxRetries(2),
				gigstack.WithSleep(func(context.Context, time.Duration) error { return nil }),
				gigstack.WithHTTPClient(&http.Client{
					Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
						*attempts++
						if *attempts == 1 {
							return &http.Response{
								StatusCode: http.StatusServiceUnavailable,
								Header:     http.Header{"Content-Type": []string{"application/json"}},
								Body:       io.NopCloser(strings.NewReader(`{"success":false,"error":{"code":"service_unavailable","message":"busy"}}`)),
							}, nil
						}
						return &http.Response{
							StatusCode: http.StatusOK,
							Header:     http.Header{"Content-Type": []string{"application/json"}},
							Body:       io.NopCloser(strings.NewReader(`{"success":true,"data":{"id":"inv_1"}}`)),
						}, nil
					}),
				}),
			)
			return c
		}

		// Default POST: no retry.
		attempts := 0
		c := makeClient(&attempts)
		if _, err := c.Invoices.CreateIncome(context.Background(), gigstack.Params{"a": 1}); err == nil {
			t.Fatal("expected 503 error on default POST")
		}
		if attempts != 1 {
			t.Errorf("default POST attempts = %d, want 1", attempts)
		}

		// WithRetryWrites(true) WITHOUT Idempotency-Key: still no retry.
		attempts = 0
		c = makeClient(&attempts)
		if _, err := c.Invoices.CreateIncome(context.Background(), gigstack.Params{"a": 1}, gigstack.WithRetryWrites(true)); err == nil {
			t.Fatal("expected 503 error on POST without Idempotency-Key")
		}
		if attempts != 1 {
			t.Errorf("POST without Idempotency-Key attempts = %d, want 1", attempts)
		}

		// WithRetryWrites(true) WITH Idempotency-Key: retries 503 and succeeds!
		attempts = 0
		c = makeClient(&attempts)
		res, err := c.Invoices.CreateIncome(
			context.Background(),
			gigstack.Params{"a": 1},
			gigstack.WithRetryWrites(true),
			gigstack.WithIdempotencyKey("idem_write_retry_001"),
		)
		if err != nil {
			t.Fatalf("expected idempotent POST retry to succeed, got: %v", err)
		}
		obj, _ := gigstack.AsObject(res)
		if obj.String("id") != "inv_1" || attempts != 2 {
			t.Errorf("unexpected result %#v / attempts %d", res, attempts)
		}
	})
}

func TestEnvelopeEmpty204AndRawRequestAndTimeout(t *testing.T) {
	t.Run("204 No Content and empty 200 tolerated", func(t *testing.T) {
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					return &http.Response{
						StatusCode: http.StatusNoContent,
						Header:     http.Header{},
						Body:       io.NopCloser(bytes.NewReader(nil)),
					}, nil
				}),
			}),
		)
		res, err := client.Clients.Delete(context.Background(), "cli_1")
		if err != nil {
			t.Fatalf("204 Delete failed: %v", err)
		}
		if res != nil {
			t.Errorf("expected nil result on 204, got %#v", res)
		}
	})

	t.Run("RawRequest returns full envelope including operation sibling", func(t *testing.T) {
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					return &http.Response{
						StatusCode: http.StatusOK,
						Header:     http.Header{"Content-Type": []string{"application/json"}, "X-Request-Id": []string{"req_raw_1"}},
						Body:       io.NopCloser(strings.NewReader(`{"success":true,"data":{"id":"wh_1"},"operation":{"id":"op_1","status":"confirmed"}}`)),
					}, nil
				}),
			}),
		)
		raw, err := client.RawRequest(context.Background(), http.MethodPost, "/webhooks", gigstack.Params{"url": "https://example.com/hook"})
		if err != nil {
			t.Fatalf("RawRequest: %v", err)
		}
		if raw.StatusCode != 200 || raw.Headers.Get("X-Request-Id") != "req_raw_1" {
			t.Errorf("unexpected raw metadata: %+v", raw)
		}
		obj, ok := gigstack.AsObject(raw.Data)
		if !ok || obj.Object("operation").String("id") != "op_1" {
			t.Errorf("expected full envelope with operation sibling, got %#v", raw.Data)
		}
	})

	t.Run("Timeout returns *TimeoutError", func(t *testing.T) {
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithMaxRetries(0),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					return nil, context.DeadlineExceeded
				}),
			}),
		)
		_, err := client.Clients.Retrieve(context.Background(), "cli_1")
		var te *gigstack.TimeoutError
		if !errors.As(err, &te) {
			t.Fatalf("expected *TimeoutError, got %T (%v)", err, err)
		}
		if te.Outcome != "unknown" {
			t.Errorf("Outcome = %q, want unknown", te.Outcome)
		}
		// Pre-expired context -> not_received.
		expiredCtx, cancel := context.WithDeadline(context.Background(), time.Now().Add(-time.Second))
		defer cancel()
		_, err = client.Clients.Retrieve(expiredCtx, "cli_1")
		if !errors.As(err, &te) || te.Outcome != "not_received" {
			t.Fatalf("expected *TimeoutError with Outcome=not_received, got %T (%+v)", err, te)
		}
	})
}
