package gigstack_test

import (
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"net/url"
	"strings"
	"testing"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func TestPaginationAllFourStyles(t *testing.T) {
	t.Run("next style preserves filters and metadata", func(t *testing.T) {
		var queries []url.Values
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithMaxRetries(0),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					queries = append(queries, r.URL.Query())
					var body string
					switch len(queries) {
					case 1:
						body = `{"success":true,"data":[{"id":"c1","name":"One"},{"id":"c2","name":"Two"}],"next":"tok_2","has_more":true,"total_results":3,"livemode":false}`
					default:
						body = `{"success":true,"data":[{"id":"c3","name":"Three"}],"next":null,"has_more":false,"total_results":3,"livemode":false}`
					}
					return &http.Response{
						StatusCode: 200,
						Header:     http.Header{"Content-Type": []string{"application/json"}},
						Body:       io.NopCloser(strings.NewReader(body)),
					}, nil
				}),
			}),
		)

		it := client.Clients.ListAutoPaging(context.Background(), gigstack.Params{
			"limit":   2,
			"created": gigstack.Params{"gte": 1700000000},
		})
		items, err := it.Collect()
		if err != nil {
			t.Fatalf("Collect: %v", err)
		}
		if len(items) != 3 {
			t.Fatalf("len(items) = %d, want 3", len(items))
		}
		if len(queries) != 2 {
			t.Fatalf("pages fetched = %d, want 2", len(queries))
		}
		if queries[1].Get("next") != "tok_2" || queries[1].Get("created[gte]") != "1700000000" {
			t.Errorf("page 2 query lost filters: %v", queries[1])
		}
		if it.Page().TotalResults == nil || *it.Page().TotalResults != 3 {
			t.Errorf("TotalResults = %v, want 3", it.Page().TotalResults)
		}
		if it.Page().Meta["livemode"] != false {
			t.Errorf("Meta missing livemode: %+v", it.Page().Meta)
		}

		// Verify DecodePage helper.
		typedPage, err := gigstack.DecodePage[gigstack.Customer](it.Page())
		if err != nil || len(typedPage.Data) != 1 || typedPage.Data[0].Name != "Three" {
			t.Errorf("DecodePage failed: %+v, err=%v", typedPage, err)
		}
	})

	t.Run("cursor style including nested items shape", func(t *testing.T) {
		var cursors []string
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithMaxRetries(0),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					cursors = append(cursors, r.URL.Query().Get("cursor"))
					var body string
					if len(cursors) == 1 {
						body = `{"success":true,"data":{"items":[{"id":"k1"}],"next_cursor":"cur_2","capabilities":{"can_create":true}}}`
					} else {
						body = `{"success":true,"data":{"items":[{"id":"k2"}],"next_cursor":null,"capabilities":{"can_create":true}}}`
					}
					return &http.Response{
						StatusCode: 200,
						Header:     http.Header{"Content-Type": []string{"application/json"}},
						Body:       io.NopCloser(strings.NewReader(body)),
					}, nil
				}),
			}),
		)

		items, err := client.APIKeys.ListScopedAutoPaging(context.Background(), gigstack.Params{"billing_account_id": "ba_1"}).Collect()
		if err != nil {
			t.Fatalf("Collect: %v", err)
		}
		if len(items) != 2 || items[0].String("id") != "k1" || items[1].String("id") != "k2" {
			t.Errorf("items = %+v, want [k1, k2]", items)
		}
		if len(cursors) != 2 || cursors[0] != "" || cursors[1] != "cur_2" {
			t.Errorf("cursors = %v, want ['', 'cur_2']", cursors)
		}
	})

	t.Run("page style stops using found/page/per_page", func(t *testing.T) {
		var pageNums []string
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithMaxRetries(0),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					pageNums = append(pageNums, r.URL.Query().Get("page"))
					p := len(pageNums)
					b, _ := json.Marshal(map[string]any{
						"success":  true,
						"data":     []any{map[string]any{"id": p}},
						"found":    3,
						"page":     p,
						"per_page": 1,
					})
					return &http.Response{
						StatusCode: 200,
						Header:     http.Header{"Content-Type": []string{"application/json"}},
						Body:       io.NopCloser(strings.NewReader(string(b))),
					}, nil
				}),
			}),
		)

		items, err := client.Clients.SearchAutoPaging(context.Background(), gigstack.Params{"q": "acme", "limit": 1}).Collect()
		if err != nil {
			t.Fatalf("Collect: %v", err)
		}
		if len(items) != 3 {
			t.Fatalf("len(items) = %d, want 3", len(items))
		}
		if strings.Join(pageNums, ",") != ",2,3" {
			t.Errorf("page params = %v, want ['', '2', '3']", pageNums)
		}
	})

	t.Run("starting_after style for SAT downloaded invoices", func(t *testing.T) {
		var saParams []string
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithMaxRetries(0),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					saParams = append(saParams, r.URL.Query().Get("starting_after"))
					var body string
					if len(saParams) == 1 {
						body = `{"success":true,"data":[{"uuid":"u1"}],"has_more":true,"next":"u1"}`
					} else {
						body = `{"success":true,"data":[{"uuid":"u2"}],"has_more":false,"next":null}`
					}
					return &http.Response{
						StatusCode: 200,
						Header:     http.Header{"Content-Type": []string{"application/json"}},
						Body:       io.NopCloser(strings.NewReader(body)),
					}, nil
				}),
			}),
		)

		items, err := client.SatBulkDownload.ListSatInvoicesAutoPaging(context.Background(), gigstack.Params{"limit": 1}).Collect()
		if err != nil {
			t.Fatalf("Collect: %v", err)
		}
		if len(items) != 2 || items[0].String("uuid") != "u1" || items[1].String("uuid") != "u2" {
			t.Errorf("items = %+v", items)
		}
		if len(saParams) != 2 || saParams[1] != "u1" {
			t.Errorf("starting_after params = %v", saParams)
		}
	})

	t.Run("mid-stream error propagates via Err()", func(t *testing.T) {
		calls := 0
		client, _ := gigstack.NewClient(
			gigstack.WithAPIKey("test_key"),
			gigstack.WithMaxRetries(0),
			gigstack.WithHTTPClient(&http.Client{
				Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
					calls++
					if calls == 1 {
						return &http.Response{
							StatusCode: 200,
							Header:     http.Header{"Content-Type": []string{"application/json"}},
							Body:       io.NopCloser(strings.NewReader(`{"success":true,"data":[{"id":"1"}],"next":"tok_2","has_more":true}`)),
						}, nil
					}
					return &http.Response{
						StatusCode: 500,
						Header:     http.Header{"Content-Type": []string{"application/json"}},
						Body:       io.NopCloser(strings.NewReader(`{"success":false,"error":{"code":"internal_server_error","message":"boom"}}`)),
					}, nil
				}),
			}),
		)

		it := client.Clients.ListAutoPaging(context.Background(), nil)
		_, err := it.Collect()
		var apiErr *gigstack.APIError
		if !errors.As(err, &apiErr) {
			t.Fatalf("expected *APIError on page 2 failure, got %v", err)
		}
	})
}
