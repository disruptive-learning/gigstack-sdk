package gigstack_test

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
	"path/filepath"
	"reflect"
	"strings"
	"testing"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

type sdkSpec struct {
	Counts struct {
		TotalOperations int `json:"total_operations"`
		Resources       int `json:"resources"`
		Paginated       int `json:"paginated"`
		Multipart       int `json:"multipart"`
		FormURLEncoded  int `json:"form_urlencoded"`
		PublicOrOAuth2  int `json:"public_or_oauth2"`
	} `json:"counts"`
	Resources []struct {
		Resource       string `json:"resource"`
		ResourcePascal string `json:"resource_pascal"`
		OperationCount int    `json:"operation_count"`
	} `json:"resources"`
	Operations []sdkOperation `json:"operations"`
}

type sdkOperation struct {
	OperationID          string   `json:"operationId"`
	Resource             string   `json:"resource"`
	ResourcePascal       string   `json:"resource_pascal"`
	MethodPascal         string   `json:"method_pascal"`
	HTTPMethod           string   `json:"http_method"`
	RelativePath         string   `json:"relative_path"`
	PathParams           []string `json:"path_params"`
	QueryParams          []string `json:"query_params"`
	RequiredQueryParams  []string `json:"required_query_params"`
	HeaderParams         []string `json:"header_params"`
	RequiredHeaderParams []string `json:"required_header_params"`
	HasBody              bool     `json:"has_body"`
	BodyFields           []string `json:"body_fields"`
	RequiredBodyFields   []string `json:"required_body_fields"`
	ContentType          *string  `json:"content_type"`
	ResponseContentTypes []string `json:"response_content_types"`
	Auth                 string   `json:"auth"`
	EnvelopeStyle        string   `json:"envelope_style"`
	UnwrapMode           string   `json:"unwrap_mode"`
	Pagination           *struct {
		Style               string  `json:"style"`
		RequestParam        string  `json:"request_param"`
		ResponseCursorField *string `json:"response_cursor_field"`
	} `json:"pagination"`
}

type roundTripFunc func(*http.Request) (*http.Response, error)

func (f roundTripFunc) RoundTrip(r *http.Request) (*http.Response, error) {
	return f(r)
}

func loadSDKOperations(t *testing.T) sdkSpec {
	t.Helper()
	raw, err := os.ReadFile(filepath.Join("..", "..", "spec", "sdk-operations.json"))
	if err != nil {
		t.Fatalf("read spec/sdk-operations.json: %v", err)
	}
	var spec sdkSpec
	if err := json.Unmarshal(raw, &spec); err != nil {
		t.Fatalf("parse spec/sdk-operations.json: %v", err)
	}
	return spec
}

func fixtureForEnvelope(op sdkOperation) (string, []byte) {
	if len(op.ResponseContentTypes) == 1 && op.ResponseContentTypes[0] == "text/html" {
		return "text/html; charset=utf-8", []byte("<html><body>authorize</body></html>")
	}

	var payload any
	switch op.EnvelopeStyle {
	case "standard":
		payload = map[string]any{
			"success":   true,
			"data":      map[string]any{"id": "res_123", "operation": op.OperationID},
			"timestamp": 1767225600000,
		}
	case "message_data":
		payload = map[string]any{
			"message": "OK",
			"data":    map[string]any{"id": "res_123", "operation": op.OperationID},
		}
	case "list_next":
		payload = map[string]any{
			"success":       true,
			"data":          []any{map[string]any{"id": "item_1"}},
			"next":          nil,
			"has_more":      false,
			"total_results": 1,
		}
	case "list_cursor":
		payload = map[string]any{
			"success":     true,
			"data":        []any{map[string]any{"id": "item_1"}},
			"next_cursor": nil,
			"has_more":    false,
		}
	case "list_page":
		payload = map[string]any{
			"success":  true,
			"data":     []any{map[string]any{"id": "item_1"}},
			"found":    1,
			"page":     1,
			"per_page": 10,
		}
	case "list_starting_after":
		payload = map[string]any{
			"success":  true,
			"data":     []any{map[string]any{"id": "item_1"}},
			"next":     nil,
			"has_more": false,
		}
	case "health":
		payload = map[string]any{
			"status": "ok",
			"module": op.Resource,
		}
	case "raw":
		payload = map[string]any{
			"raw_ok":    true,
			"operation": op.OperationID,
		}
	default:
		payload = map[string]any{
			"success": true,
			"data":    map[string]any{"id": "res_123"},
		}
	}

	b, _ := json.Marshal(payload)
	return "application/json", b
}

func buildSyntheticBody(op sdkOperation) any {
	ct := ""
	if op.ContentType != nil {
		ct = *op.ContentType
	}
	if ct == "multipart/form-data" {
		p := gigstack.Params{}
		fileFields := map[string]bool{
			"file": true, "cert": true, "key": true,
			"movements_file": true, "commissions_file": true,
		}
		for _, field := range op.BodyFields {
			if fileFields[field] {
				p[field] = gigstack.FileUpload{
					Filename:    field + ".bin",
					Content:     []byte("synthetic-file-bytes"),
					ContentType: "application/octet-stream",
				}
			} else {
				p[field] = "test_" + field
			}
		}
		if len(p) == 0 {
			p["file"] = gigstack.FileUpload{Filename: "test.bin", Content: []byte("bytes")}
		}
		return p
	}
	if ct == "application/x-www-form-urlencoded" {
		p := gigstack.Params{}
		for _, f := range op.BodyFields {
			p[f] = "val_" + f
		}
		return p
	}
	if op.HasBody {
		p := gigstack.Params{}
		for _, f := range op.RequiredBodyFields {
			p[f] = "val_" + f
		}
		if len(p) == 0 && ct == "application/json" {
			p["test"] = true
		}
		return p
	}
	return nil
}

func TestParityAll378Operations(t *testing.T) {
	spec := loadSDKOperations(t)
	if len(spec.Operations) != 378 {
		t.Fatalf("expected 378 operations in spec, got %d", len(spec.Operations))
	}
	if len(spec.Resources) != 30 {
		t.Fatalf("expected 30 resources in spec, got %d", len(spec.Resources))
	}

	var captured *http.Request
	var capturedBody []byte
	var currentOp sdkOperation

	mockTransport := roundTripFunc(func(req *http.Request) (*http.Response, error) {
		captured = req.Clone(req.Context())
		if req.Body != nil {
			b, _ := io.ReadAll(req.Body)
			capturedBody = b
		} else {
			capturedBody = nil
		}
		ct, respBytes := fixtureForEnvelope(currentOp)
		return &http.Response{
			StatusCode: http.StatusOK,
			Header:     http.Header{"Content-Type": []string{ct}},
			Body:       io.NopCloser(bytes.NewReader(respBytes)),
		}, nil
	})

	client, err := gigstack.NewClient(
		gigstack.WithAPIKey("test_api_key_parity_123"),
		gigstack.WithBaseURL("https://api.gigstack.io/v2"),
		gigstack.WithMaxRetries(0),
		gigstack.WithHTTPClient(&http.Client{Transport: mockTransport}),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	keylessClient, err := gigstack.NewClient(
		gigstack.WithAPIKey(""),
		gigstack.WithBaseURL("https://api.gigstack.io/v2"),
		gigstack.WithMaxRetries(0),
		gigstack.WithHTTPClient(&http.Client{Transport: mockTransport}),
	)
	if err != nil {
		t.Fatalf("NewClient (keyless): %v", err)
	}

	clientVal := reflect.ValueOf(client).Elem()
	keylessVal := reflect.ValueOf(keylessClient).Elem()

	// Verify all 30 resources exist as exported fields on Client.
	for _, res := range spec.Resources {
		field := clientVal.FieldByName(res.ResourcePascal)
		if !field.IsValid() || field.IsNil() {
			t.Fatalf("Client missing resource field %q", res.ResourcePascal)
		}
	}

	ctx := context.Background()
	ctxType := reflect.TypeOf((*context.Context)(nil)).Elem()
	paramsType := reflect.TypeOf(gigstack.Params{})
	reqOptSliceType := reflect.TypeOf([]gigstack.RequestOption{})

	tested := 0
	publicTested := 0
	bearerCheckedKeyless := false

	for _, op := range spec.Operations {
		op := op
		currentOp = op
		captured = nil
		capturedBody = nil

		resField := clientVal.FieldByName(op.ResourcePascal)
		if !resField.IsValid() {
			t.Fatalf("missing resource %s for %s", op.ResourcePascal, op.OperationID)
		}
		method := resField.MethodByName(op.MethodPascal)
		if !method.IsValid() {
			t.Fatalf("missing method %s.%s for %s", op.ResourcePascal, op.MethodPascal, op.OperationID)
		}

		mt := method.Type()
		if mt.NumIn() < 2 {
			t.Fatalf("%s.%s has too few params (%d)", op.ResourcePascal, op.MethodPascal, mt.NumIn())
		}
		if !mt.In(0).Implements(ctxType) {
			t.Fatalf("%s.%s first param must be context.Context, got %v", op.ResourcePascal, op.MethodPascal, mt.In(0))
		}
		if !mt.IsVariadic() || mt.In(mt.NumIn()-1) != reqOptSliceType {
			t.Fatalf("%s.%s must end with ...RequestOption", op.ResourcePascal, op.MethodPascal)
		}

		// Build arguments.
		callArgs := []reflect.Value{reflect.ValueOf(ctx)}
		expectedPath := "/v2" + op.RelativePath
		for i, pp := range op.PathParams {
			val := fmt.Sprintf("test_%s_%d", pp, i)
			// Exercise URL encoding of spaces and '+' on a sample of path-parameterized ops.
			if tested%25 == 0 {
				val = fmt.Sprintf("id %s+1", pp)
			}
			callArgs = append(callArgs, reflect.ValueOf(val))
			expectedPath = strings.ReplaceAll(expectedPath, "{"+pp+"}", url.PathEscape(val))
		}

		var reqOpts []gigstack.RequestOption
		for _, rh := range op.RequiredHeaderParams {
			if strings.EqualFold(rh, "Idempotency-Key") {
				reqOpts = append(reqOpts, gigstack.WithIdempotencyKey("idem_parity_0123456789"))
			}
		}

		reqQuery := gigstack.Params{}
		for _, rq := range op.RequiredQueryParams {
			reqQuery[rq] = "q_" + rq
		}

		// Check if method takes an intermediate params/body argument before ...RequestOption.
		fixedCount := mt.NumIn() - 1
		if fixedCount == 1+len(op.PathParams)+1 {
			extraType := mt.In(1 + len(op.PathParams))
			if extraType == paramsType {
				callArgs = append(callArgs, reflect.ValueOf(reqQuery))
			} else {
				// body any
				body := buildSyntheticBody(op)
				if body == nil {
					callArgs = append(callArgs, reflect.Zero(extraType))
				} else {
					callArgs = append(callArgs, reflect.ValueOf(body))
				}
				if len(reqQuery) > 0 {
					reqOpts = append(reqOpts, gigstack.WithRequestQuery(reqQuery))
				}
			}
		} else if fixedCount == 1+len(op.PathParams) {
			if len(reqQuery) > 0 {
				reqOpts = append(reqOpts, gigstack.WithRequestQuery(reqQuery))
			}
		} else {
			t.Fatalf("%s.%s unexpected param count %d (pathParams=%d)", op.ResourcePascal, op.MethodPascal, mt.NumIn(), len(op.PathParams))
		}

		for _, opt := range reqOpts {
			callArgs = append(callArgs, reflect.ValueOf(opt))
		}

		results := method.Call(callArgs)
		if len(results) != 2 {
			t.Fatalf("%s.%s expected 2 return values, got %d", op.ResourcePascal, op.MethodPascal, len(results))
		}
		if !results[1].IsNil() {
			t.Fatalf("%s.%s returned unexpected error: %v", op.ResourcePascal, op.MethodPascal, results[1].Interface())
		}
		if captured == nil {
			t.Fatalf("%s.%s did not execute an HTTP request", op.ResourcePascal, op.MethodPascal)
		}

		// Assert HTTP method and exact path.
		if captured.Method != op.HTTPMethod {
			t.Errorf("%s.%s method = %s, want %s", op.ResourcePascal, op.MethodPascal, captured.Method, op.HTTPMethod)
		}
		if captured.URL.EscapedPath() != expectedPath {
			t.Errorf("%s.%s path = %s, want %s", op.ResourcePascal, op.MethodPascal, captured.URL.EscapedPath(), expectedPath)
		}

		// Assert User-Agent and absence of X-Gigstack-Client.
		ua := captured.Header.Get("User-Agent")
		if !strings.HasPrefix(ua, "gigstack-sdk-go/") {
			t.Errorf("%s.%s User-Agent = %q, want prefix gigstack-sdk-go/", op.ResourcePascal, op.MethodPascal, ua)
		}
		if xgc := captured.Header.Get("X-Gigstack-Client"); xgc != "" {
			t.Errorf("%s.%s must not send X-Gigstack-Client, got %q", op.ResourcePascal, op.MethodPascal, xgc)
		}

		// Assert Authorization header.
		authHeader := captured.Header.Get("Authorization")
		if op.Auth == "bearer" {
			if authHeader != "Bearer test_api_key_parity_123" {
				t.Errorf("%s.%s Authorization = %q, want Bearer token", op.ResourcePascal, op.MethodPascal, authHeader)
			}
			// Verify keyless client fails with *AuthenticationError on bearer endpoints (sample).
			if !bearerCheckedKeyless {
				bearerCheckedKeyless = true
				klMethod := keylessVal.FieldByName(op.ResourcePascal).MethodByName(op.MethodPascal)
				klRes := klMethod.Call(callArgs)
				if klRes[1].IsNil() {
					t.Errorf("%s.%s expected *AuthenticationError when API key is missing", op.ResourcePascal, op.MethodPascal)
				} else {
					var authErr *gigstack.AuthenticationError
					if !errors.As(klRes[1].Interface().(error), &authErr) {
						t.Errorf("%s.%s expected *AuthenticationError, got %T", op.ResourcePascal, op.MethodPascal, klRes[1].Interface())
					}
				}
			}
		} else {
			if authHeader != "" {
				t.Errorf("%s.%s public/oauth2 endpoint should not send Authorization, got %q", op.ResourcePascal, op.MethodPascal, authHeader)
			}
			// Verify public/oauth2 endpoints succeed without an API key.
			klMethod := keylessVal.FieldByName(op.ResourcePascal).MethodByName(op.MethodPascal)
			klRes := klMethod.Call(callArgs)
			if !klRes[1].IsNil() {
				t.Errorf("%s.%s keyless call failed: %v", op.ResourcePascal, op.MethodPascal, klRes[1].Interface())
			}
			publicTested++
		}

		// Assert Content-Type for declared body types.
		if op.ContentType != nil {
			gotCT := captured.Header.Get("Content-Type")
			switch *op.ContentType {
			case "application/json":
				if !strings.HasPrefix(gotCT, "application/json") {
					t.Errorf("%s.%s Content-Type = %q, want application/json", op.ResourcePascal, op.MethodPascal, gotCT)
				}
			case "multipart/form-data":
				if !strings.HasPrefix(gotCT, "multipart/form-data; boundary=") {
					t.Errorf("%s.%s Content-Type = %q, want multipart/form-data with boundary", op.ResourcePascal, op.MethodPascal, gotCT)
				}
				if len(capturedBody) == 0 {
					t.Errorf("%s.%s multipart body was empty", op.ResourcePascal, op.MethodPascal)
				}
			case "application/x-www-form-urlencoded":
				if !strings.HasPrefix(gotCT, "application/x-www-form-urlencoded") {
					t.Errorf("%s.%s Content-Type = %q, want application/x-www-form-urlencoded", op.ResourcePascal, op.MethodPascal, gotCT)
				}
			}
		}

		// Assert response unwrapping according to unwrap_mode.
		val := results[0].Interface()
		switch op.UnwrapMode {
		case "page":
			page, ok := val.(*gigstack.Page[gigstack.Object])
			if !ok || page == nil {
				t.Errorf("%s.%s expected *Page[Object], got %T", op.ResourcePascal, op.MethodPascal, val)
			} else if len(page.Data) != 1 || page.Data[0].String("id") != "item_1" {
				t.Errorf("%s.%s unexpected page data: %+v", op.ResourcePascal, op.MethodPascal, page.Data)
			}
		case "data":
			obj, ok := gigstack.AsObject(val)
			if !ok || obj.String("id") != "res_123" {
				t.Errorf("%s.%s expected unwrapped data object {id:res_123}, got %#v", op.ResourcePascal, op.MethodPascal, val)
			}
		case "raw":
			if len(op.ResponseContentTypes) == 1 && op.ResponseContentTypes[0] == "text/html" {
				if s, ok := val.(string); !ok || !strings.Contains(s, "authorize") {
					t.Errorf("%s.%s expected HTML string, got %#v", op.ResourcePascal, op.MethodPascal, val)
				}
			} else if obj, ok := gigstack.AsObject(val); !ok || (obj.String("status") != "ok" && !obj.Bool("raw_ok")) {
				t.Errorf("%s.%s expected raw JSON object, got %#v", op.ResourcePascal, op.MethodPascal, val)
			}
		}

		tested++
	}

	if tested != 378 {
		t.Fatalf("tested %d operations, want 378", tested)
	}
	if publicTested != spec.Counts.PublicOrOAuth2 {
		t.Fatalf("tested %d public/oauth2 operations, want %d", publicTested, spec.Counts.PublicOrOAuth2)
	}
	t.Logf("Verified %d/378 operations across %d resources (public/oauth2: %d)", tested, len(spec.Resources), publicTested)
}

func TestParityAll40AutoPagingMethods(t *testing.T) {
	spec := loadSDKOperations(t)

	var currentOp sdkOperation
	var pageCalls int
	var secondPageQuery url.Values

	mockTransport := roundTripFunc(func(req *http.Request) (*http.Response, error) {
		pageCalls++
		if pageCalls == 2 {
			secondPageQuery = req.URL.Query()
		}

		var payload map[string]any
		switch currentOp.Pagination.Style {
		case "next":
			if pageCalls == 1 {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p1"}}, "next": "tok_2", "has_more": true, "total_results": 2}
			} else {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p2"}}, "next": nil, "has_more": false, "total_results": 2}
			}
		case "cursor":
			if pageCalls == 1 {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p1"}}, "next_cursor": "cur_2", "has_more": true}
			} else {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p2"}}, "next_cursor": nil, "has_more": false}
			}
		case "page":
			if pageCalls == 1 {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p1"}}, "found": 2, "page": 1, "per_page": 1}
			} else {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p2"}}, "found": 2, "page": 2, "per_page": 1}
			}
		case "starting_after":
			if pageCalls == 1 {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p1"}}, "next": "sa_2", "has_more": true}
			} else {
				payload = map[string]any{"success": true, "data": []any{map[string]any{"id": "p2"}}, "next": nil, "has_more": false}
			}
		default:
			t.Fatalf("unknown pagination style %q", currentOp.Pagination.Style)
		}

		b, _ := json.Marshal(payload)
		return &http.Response{
			StatusCode: http.StatusOK,
			Header:     http.Header{"Content-Type": []string{"application/json"}},
			Body:       io.NopCloser(bytes.NewReader(b)),
		}, nil
	})

	client, err := gigstack.NewClient(
		gigstack.WithAPIKey("test_api_key_paging_123"),
		gigstack.WithBaseURL("https://api.gigstack.io/v2"),
		gigstack.WithMaxRetries(0),
		gigstack.WithHTTPClient(&http.Client{Transport: mockTransport}),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	clientVal := reflect.ValueOf(client).Elem()
	ctx := context.Background()

	paginatedCount := 0
	for _, op := range spec.Operations {
		if op.Pagination == nil {
			continue
		}
		paginatedCount++
		currentOp = op
		pageCalls = 0
		secondPageQuery = nil

		resField := clientVal.FieldByName(op.ResourcePascal)
		autoName := op.MethodPascal + "AutoPaging"
		method := resField.MethodByName(autoName)
		if !method.IsValid() {
			t.Fatalf("missing auto-paging method %s.%s", op.ResourcePascal, autoName)
		}

		callArgs := []reflect.Value{reflect.ValueOf(ctx)}
		for _, pp := range op.PathParams {
			callArgs = append(callArgs, reflect.ValueOf("test_"+pp))
		}
		query := gigstack.Params{"limit": 1}
		for _, rq := range op.RequiredQueryParams {
			query[rq] = "q_" + rq
		}
		callArgs = append(callArgs, reflect.ValueOf(query))

		res := method.Call(callArgs)
		if len(res) != 1 {
			t.Fatalf("%s.%s expected 1 return value, got %d", op.ResourcePascal, autoName, len(res))
		}
		iter, ok := res[0].Interface().(*gigstack.PageIterator[gigstack.Object])
		if !ok || iter == nil {
			t.Fatalf("%s.%s expected *PageIterator[Object], got %T", op.ResourcePascal, autoName, res[0].Interface())
		}

		items, err := iter.Collect()
		if err != nil {
			t.Fatalf("%s.%s Collect() error: %v", op.ResourcePascal, autoName, err)
		}
		if len(items) != 2 || items[0].String("id") != "p1" || items[1].String("id") != "p2" {
			t.Errorf("%s.%s collected %+v, want [p1, p2]", op.ResourcePascal, autoName, items)
		}
		if pageCalls != 2 {
			t.Errorf("%s.%s made %d requests, want 2", op.ResourcePascal, autoName, pageCalls)
		}
		if secondPageQuery == nil || secondPageQuery.Get(op.Pagination.RequestParam) == "" {
			t.Errorf("%s.%s missing pagination param %q on page 2 (query=%v)", op.ResourcePascal, autoName, op.Pagination.RequestParam, secondPageQuery)
		}
	}

	if paginatedCount != 40 {
		t.Fatalf("tested %d auto-paging methods, want 40", paginatedCount)
	}
	t.Logf("Verified %d/40 AutoPaging methods across all 4 pagination styles", paginatedCount)
}
