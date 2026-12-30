package gigstack_test

import (
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"strings"
	"testing"
	"time"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func TestErrorShapesFromTestVectors(t *testing.T) {
	tv := loadTestVectors(t)
	if len(tv.ErrorShapes) == 0 {
		t.Fatal("no error_shapes in test-vectors.json")
	}

	for _, tc := range tv.ErrorShapes {
		tc := tc
		t.Run(tc.Name, func(t *testing.T) {
			bodyBytes, _ := json.Marshal(tc.Body)
			client, err := gigstack.NewClient(
				gigstack.WithAPIKey("test_key"),
				gigstack.WithMaxRetries(0),
				gigstack.WithHTTPClient(&http.Client{
					Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
						return &http.Response{
							StatusCode: tc.Status,
							Header: http.Header{
								"Content-Type": []string{"application/json"},
								"X-Request-Id": []string{"req_" + tc.Name},
							},
							Body: io.NopCloser(strings.NewReader(string(bodyBytes))),
						}, nil
					}),
				}),
			)
			if err != nil {
				t.Fatalf("NewClient: %v", err)
			}

			_, err = client.Clients.Retrieve(context.Background(), "cli_1")
			if err == nil {
				t.Fatalf("expected error for %s, got nil", tc.Name)
			}

			// Every typed error must unwrap to base *gigstack.Error.
			var baseErr *gigstack.Error
			if !errors.As(err, &baseErr) {
				t.Fatalf("errors.As(*gigstack.Error) failed for %T", err)
			}
			if baseErr.StatusCode != tc.Status {
				t.Errorf("StatusCode = %d, want %d", baseErr.StatusCode, tc.Status)
			}
			if baseErr.RequestID != "req_"+tc.Name {
				t.Errorf("RequestID = %q, want req_%s", baseErr.RequestID, tc.Name)
			}

			switch tc.ExpectedClass {
			case "ValidationError":
				var target *gigstack.ValidationError
				if !errors.As(err, &target) {
					t.Errorf("got %T, want *ValidationError", err)
				}
			case "AuthenticationError":
				var target *gigstack.AuthenticationError
				if !errors.As(err, &target) {
					t.Errorf("got %T, want *AuthenticationError", err)
				}
			case "ConflictError":
				var target *gigstack.ConflictError
				if !errors.As(err, &target) {
					t.Errorf("got %T, want *ConflictError", err)
				}
			case "ApiError":
				var target *gigstack.APIError
				if !errors.As(err, &target) {
					t.Errorf("got %T, want *APIError", err)
				}
			case "LockedError":
				var target *gigstack.LockedError
				if !errors.As(err, &target) {
					t.Errorf("got %T, want *LockedError", err)
				}
			case "RateLimitError":
				var target *gigstack.RateLimitError
				if !errors.As(err, &target) {
					t.Errorf("got %T, want *RateLimitError", err)
				} else if tc.ExpectedRetryable != nil && target.Retryable != *tc.ExpectedRetryable {
					t.Errorf("Retryable = %v, want %v", target.Retryable, *tc.ExpectedRetryable)
				}
			default:
				t.Fatalf("unhandled expected_class %q", tc.ExpectedClass)
			}

			if tc.ExpectedCode != nil && baseErr.Code != *tc.ExpectedCode {
				t.Errorf("Code = %q, want %q", baseErr.Code, *tc.ExpectedCode)
			}
			if tc.ExpectedCode == nil && baseErr.Code != "" {
				t.Errorf("Code = %q, want empty", baseErr.Code)
			}
			if tc.ExpectedMessageContains != "" && !strings.Contains(baseErr.Message, tc.ExpectedMessageContains) {
				t.Errorf("Message %q does not contain %q", baseErr.Message, tc.ExpectedMessageContains)
			}
		})
	}
}

func TestAdditionalErrorTypesAndNonJSONFallback(t *testing.T) {
	cases := []struct {
		name      string
		status    int
		headers   http.Header
		body      string
		checkType func(t *testing.T, err error)
	}{
		{
			name:   "403 PermissionError",
			status: http.StatusForbidden,
			body:   `{"success":false,"error":{"code":"forbidden","message":"API Key inválida."}}`,
			checkType: func(t *testing.T, err error) {
				var pe *gigstack.PermissionError
				if !errors.As(err, &pe) || pe.Code != "forbidden" {
					t.Errorf("expected *PermissionError, got %T (%v)", err, err)
				}
			},
		},
		{
			name:   "404 NotFoundError with simple string error",
			status: http.StatusNotFound,
			body:   `{"error":"Files not found"}`,
			checkType: func(t *testing.T, err error) {
				var nf *gigstack.NotFoundError
				if !errors.As(err, &nf) || nf.Message != "Files not found" {
					t.Errorf("expected *NotFoundError with 'Files not found', got %T (%+v)", err, nf)
				}
			},
		},
		{
			name:   "400 message array shape",
			status: http.StatusBadRequest,
			body:   `{"message":["tax_id is required","zip is required"]}`,
			checkType: func(t *testing.T, err error) {
				var ve *gigstack.ValidationError
				if !errors.As(err, &ve) || !strings.Contains(ve.Message, "tax_id is required") {
					t.Errorf("expected *ValidationError with joined messages, got %T (%+v)", err, ve)
				}
			},
		},
		{
			name:    "429 transient with Retry-After seconds",
			status:  http.StatusTooManyRequests,
			headers: http.Header{"Retry-After": []string{"15"}},
			body:    `{"success":false,"error":{"code":"rate_limit_exceeded","message":"Too many requests"}}`,
			checkType: func(t *testing.T, err error) {
				var rle *gigstack.RateLimitError
				if !errors.As(err, &rle) {
					t.Fatalf("expected *RateLimitError, got %T", err)
				}
				if !rle.Retryable {
					t.Errorf("expected Retryable=true")
				}
				if rle.RetryAfter == nil || *rle.RetryAfter != 15*time.Second {
					t.Errorf("RetryAfter = %v, want 15s", rle.RetryAfter)
				}
			},
		},
		{
			name:    "502 HTML proxy fallback",
			status:  http.StatusBadGateway,
			headers: http.Header{"Content-Type": []string{"text/html"}},
			body:    `<html><body>502 Bad Gateway</body></html>`,
			checkType: func(t *testing.T, err error) {
				var ae *gigstack.APIError
				if !errors.As(err, &ae) || !strings.Contains(ae.Message, "502 Bad Gateway") {
					t.Errorf("expected *APIError preserving HTML text, got %T (%v)", err, err)
				}
			},
		},
		{
			name:   "Gateway numeric code 401",
			status: http.StatusUnauthorized,
			body:   `{"code":401,"message":"Jwt is missing"}`,
			checkType: func(t *testing.T, err error) {
				var ae *gigstack.AuthenticationError
				if !errors.As(err, &ae) || ae.Message != "Jwt is missing" {
					t.Errorf("expected *AuthenticationError with 'Jwt is missing', got %T (%v)", err, err)
				}
			},
		},
	}

	for _, tc := range cases {
		tc := tc
		t.Run(tc.name, func(t *testing.T) {
			hdr := tc.headers
			if hdr == nil {
				hdr = http.Header{"Content-Type": []string{"application/json"}}
			}
			client, _ := gigstack.NewClient(
				gigstack.WithAPIKey("test_key"),
				gigstack.WithMaxRetries(0),
				gigstack.WithHTTPClient(&http.Client{
					Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
						return &http.Response{
							StatusCode: tc.status,
							Header:     hdr,
							Body:       io.NopCloser(strings.NewReader(tc.body)),
						}, nil
					}),
				}),
			)
			_, err := client.Clients.Retrieve(context.Background(), "cli_1")
			if err == nil {
				t.Fatal("expected error")
			}
			tc.checkType(t, err)
		})
	}
}
