package gigstack_test

import (
	"bytes"
	"context"
	"encoding/base64"
	"encoding/json"
	"io"
	"mime"
	"mime/multipart"
	"net/http"
	"strings"
	"testing"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func parseMultipartRequest(t *testing.T, r *http.Request) (fields map[string]string, files map[string]gigstack.FileUpload) {
	t.Helper()
	mediaType, params, err := mime.ParseMediaType(r.Header.Get("Content-Type"))
	if err != nil {
		t.Fatalf("ParseMediaType(%q): %v", r.Header.Get("Content-Type"), err)
	}
	if mediaType != "multipart/form-data" {
		t.Fatalf("mediaType = %q, want multipart/form-data", mediaType)
	}
	mr := multipart.NewReader(r.Body, params["boundary"])
	fields = map[string]string{}
	files = map[string]gigstack.FileUpload{}
	for {
		part, err := mr.NextPart()
		if err == io.EOF {
			break
		}
		if err != nil {
			t.Fatalf("NextPart: %v", err)
		}
		data, err := io.ReadAll(part)
		if err != nil {
			t.Fatalf("ReadAll part: %v", err)
		}
		if part.FileName() != "" {
			files[part.FormName()] = gigstack.FileUpload{
				Filename:    part.FileName(),
				Content:     data,
				ContentType: part.Header.Get("Content-Type"),
			}
		} else {
			fields[part.FormName()] = string(data)
		}
	}
	return fields, files
}

func TestAll8MultipartUploadEndpoints(t *testing.T) {
	var lastFields map[string]string
	var lastFiles map[string]gigstack.FileUpload
	var lastPath string

	client, err := gigstack.NewClient(
		gigstack.WithAPIKey("test_key"),
		gigstack.WithMaxRetries(0),
		gigstack.WithHTTPClient(&http.Client{
			Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
				lastPath = r.URL.Path
				lastFields, lastFiles = parseMultipartRequest(t, r)
				return &http.Response{
					StatusCode: 200,
					Header:     http.Header{"Content-Type": []string{"application/json"}},
					Body:       io.NopCloser(strings.NewReader(`{"success":true,"data":{"uploaded":true}}`)),
				}, nil
			}),
		}),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	ctx := context.Background()
	pngFile := gigstack.FileUpload{Filename: "logo.png", Content: []byte("PNGDATA"), ContentType: "image/png"}
	pdfFile := gigstack.FileUpload{Filename: "doc.pdf", Content: []byte("PDFDATA"), ContentType: "application/pdf"}
	cerFile := gigstack.FileUpload{Filename: "fiel.cer", Content: []byte("CERDATA"), ContentType: "application/pkix-cert"}
	keyFile := gigstack.FileUpload{Filename: "fiel.key", Content: []byte("KEYDATA"), ContentType: "application/octet-stream"}

	// 1. Branding.UploadLogo (using *MultipartForm)
	if _, err := client.Branding.UploadLogo(ctx, "team_1", &gigstack.MultipartForm{
		Files: map[string]gigstack.FileUpload{"file": pngFile},
	}); err != nil {
		t.Fatalf("Branding.UploadLogo: %v", err)
	}
	if lastPath != "/v2/teams/team_1/brand/logo" || string(lastFiles["file"].Content) != "PNGDATA" || lastFiles["file"].ContentType != "image/png" {
		t.Errorf("Branding.UploadLogo mismatch: path=%s files=%+v", lastPath, lastFiles)
	}

	// 2. Clients.UploadSupportDocument
	if _, err := client.Clients.UploadSupportDocument(ctx, "cli_1", gigstack.Params{
		"file": pdfFile, "documentType": "contract", "name": "MSA",
	}); err != nil {
		t.Fatalf("Clients.UploadSupportDocument: %v", err)
	}
	if lastPath != "/v2/clients/cli_1/support-documents" || lastFields["documentType"] != "contract" || lastFiles["file"].Filename != "doc.pdf" {
		t.Errorf("Clients.UploadSupportDocument mismatch: %s %+v %+v", lastPath, lastFields, lastFiles)
	}

	// 3. Clients.UploadCsf
	if _, err := client.Clients.UploadCsf(ctx, gigstack.Params{"file": pdfFile}, gigstack.WithRequestQuery(gigstack.Params{"client_id": "cli_1"})); err != nil {
		t.Fatalf("Clients.UploadCsf: %v", err)
	}
	if lastPath != "/v2/clients/csf" || string(lastFiles["file"].Content) != "PDFDATA" {
		t.Errorf("Clients.UploadCsf mismatch")
	}

	// 4. Invoices.UploadSupportDocument
	if _, err := client.Invoices.UploadSupportDocument(ctx, "inv_1", gigstack.Params{"file": pdfFile, "documentType": "po"}); err != nil {
		t.Fatalf("Invoices.UploadSupportDocument: %v", err)
	}
	if lastPath != "/v2/invoices/inv_1/support-documents" || lastFields["documentType"] != "po" {
		t.Errorf("Invoices.UploadSupportDocument mismatch")
	}

	// 5. Payments.UploadSupportDocument
	if _, err := client.Payments.UploadSupportDocument(ctx, "pay_1", gigstack.Params{"file": pdfFile, "documentType": "wire"}); err != nil {
		t.Fatalf("Payments.UploadSupportDocument: %v", err)
	}
	if lastPath != "/v2/payments/pay_1/support-documents" || lastFields["documentType"] != "wire" {
		t.Errorf("Payments.UploadSupportDocument mismatch")
	}

	// 6. PlatformPayouts.CreateRun
	if _, err := client.PlatformPayouts.CreateRun(ctx, gigstack.Params{
		"movements_file":   gigstack.FileUpload{Filename: "mov.csv", Content: []byte("a,b"), ContentType: "text/csv"},
		"commissions_file": gigstack.FileUpload{Filename: "com.csv", Content: []byte("c,d"), ContentType: "text/csv"},
	}, gigstack.WithIdempotencyKey("idem_payout_0001")); err != nil {
		t.Fatalf("PlatformPayouts.CreateRun: %v", err)
	}
	if lastPath != "/v2/platform-payouts" || string(lastFiles["movements_file"].Content) != "a,b" || string(lastFiles["commissions_file"].Content) != "c,d" {
		t.Errorf("PlatformPayouts.CreateRun mismatch")
	}

	// 7. SatBulkDownload.UploadFiel
	if _, err := client.SatBulkDownload.UploadFiel(ctx, gigstack.Params{
		"cert": cerFile, "key": keyFile, "password": "secret", "sync_period": "daily",
	}); err != nil {
		t.Fatalf("SatBulkDownload.UploadFiel: %v", err)
	}
	if lastPath != "/v2/invoices/download/fiel" || lastFields["password"] != "secret" || string(lastFiles["cert"].Content) != "CERDATA" {
		t.Errorf("SatBulkDownload.UploadFiel mismatch")
	}

	// 8. Teams.ConnectSat
	if _, err := client.Teams.ConnectSat(ctx, "team_1", gigstack.Params{
		"cert": cerFile, "key": keyFile, "keyPass": "secret2",
	}); err != nil {
		t.Fatalf("Teams.ConnectSat: %v", err)
	}
	if lastPath != "/v2/teams/team_1/sat-connection" || lastFields["keyPass"] != "secret2" || string(lastFiles["key"].Content) != "KEYDATA" {
		t.Errorf("Teams.ConnectSat mismatch")
	}
}

func TestBinaryDownloadHelpers(t *testing.T) {
	pdfBytes := []byte("%PDF-1.7 invoice-content")
	xmlBytes := []byte(`<?xml version="1.0"?><cfdi:Comprobante/>`)
	zipBytes := []byte("PK\x03\x04zip-bytes")

	payrollMode := "raw"

	client, err := gigstack.NewClient(
		gigstack.WithAPIKey("test_key"),
		gigstack.WithMaxRetries(0),
		gigstack.WithHTTPClient(&http.Client{
			Transport: roundTripFunc(func(r *http.Request) (*http.Response, error) {
				switch r.URL.Path {
				case "/v2/invoices/inv_1/files":
					if r.URL.Query().Get("delivery") == "download" {
						return jsonResp(map[string]any{
							"message": "ok",
							"data": []any{
								map[string]any{"url": "https://storage.example/inv_1.pdf", "filename": "inv_1.pdf", "type": "application/pdf"},
								map[string]any{"url": "https://storage.example/inv_1.xml", "filename": "inv_1.xml", "type": "application/xml"},
							},
						}), nil
					}
					if r.URL.Query().Get("file_type") == "pdf" {
						return jsonResp(map[string]any{
							"message": "ok",
							"data":    []any{map[string]any{"content": base64.StdEncoding.EncodeToString(pdfBytes), "filename": "inv_1.pdf", "type": "application/pdf"}},
						}), nil
					}
					return jsonResp(map[string]any{
						"message": "ok",
						"data":    []any{map[string]any{"content": base64.StdEncoding.EncodeToString(xmlBytes), "filename": "inv_1.xml", "type": "application/xml"}},
					}), nil

				case "/v2/retentions/ret_1/files":
					if r.URL.Query().Get("file_type") == "pdf" {
						return jsonResp(map[string]any{
							"success": true,
							"data":    []any{map[string]any{"content": base64.StdEncoding.EncodeToString(pdfBytes), "filename": "ret_1.pdf", "type": "application/pdf"}},
						}), nil
					}
					return jsonResp(map[string]any{
						"success": true,
						"data":    []any{map[string]any{"content": base64.StdEncoding.EncodeToString(xmlBytes), "filename": "ret_1.xml", "type": "application/xml"}},
					}), nil

				case "/v2/payroll/receipts/pay_1/files":
					if payrollMode == "raw" {
						return &http.Response{
							StatusCode: 200,
							Header: http.Header{
								"Content-Type":        []string{"application/xml"},
								"Content-Disposition": []string{`attachment; filename="uuid-payroll.xml"`},
							},
							Body: io.NopCloser(bytes.NewReader(xmlBytes)),
						}, nil
					}
					return jsonResp(map[string]any{
						"success": true,
						"data": map[string]any{
							"files": []any{map[string]any{
								"content":  base64.StdEncoding.EncodeToString(xmlBytes),
								"filename": "payroll-b64.xml",
								"type":     "application/xml",
							}},
						},
					}), nil

				case "/v2/invoices/download/package/pkg_1":
					return jsonResp(map[string]any{
						"success": true,
						"data": map[string]any{
							"content":      base64.StdEncoding.EncodeToString(zipBytes),
							"filename":     "pkg_1.zip",
							"content_type": "application/zip",
						},
					}), nil

				case "/v2/invoices/sat/uuid-123/pdf":
					return jsonResp(map[string]any{
						"pdf": base64.StdEncoding.EncodeToString(pdfBytes),
					}), nil
				}
				return &http.Response{StatusCode: 404, Body: io.NopCloser(strings.NewReader(`{"error":"not found"}`))}, nil
			}),
		}),
	)
	if err != nil {
		t.Fatalf("NewClient: %v", err)
	}

	ctx := context.Background()

	f, err := client.Invoices.DownloadPDF(ctx, "inv_1")
	if err != nil || !bytes.Equal(f.Data, pdfBytes) || f.Filename != "inv_1.pdf" || f.ContentType != "application/pdf" {
		t.Fatalf("Invoices.DownloadPDF failed: %+v err=%v", f, err)
	}

	f, err = client.Invoices.DownloadXML(ctx, "inv_1")
	if err != nil || !bytes.Equal(f.Data, xmlBytes) || f.Filename != "inv_1.xml" {
		t.Fatalf("Invoices.DownloadXML failed: %+v err=%v", f, err)
	}

	urls, err := client.Invoices.GetDownloadURLs(ctx, "inv_1")
	if err != nil || len(urls.Files) != 2 || urls.Files[0].URL != "https://storage.example/inv_1.pdf" {
		t.Fatalf("Invoices.GetDownloadURLs failed: %+v err=%v", urls, err)
	}

	f, err = client.Retentions.DownloadPDF(ctx, "ret_1")
	if err != nil || !bytes.Equal(f.Data, pdfBytes) {
		t.Fatalf("Retentions.DownloadPDF failed: %+v err=%v", f, err)
	}

	f, err = client.Retentions.DownloadXML(ctx, "ret_1")
	if err != nil || !bytes.Equal(f.Data, xmlBytes) {
		t.Fatalf("Retentions.DownloadXML failed: %+v err=%v", f, err)
	}

	// Payroll raw XML
	f, err = client.Payroll.DownloadXML(ctx, "pay_1")
	if err != nil || !bytes.Equal(f.Data, xmlBytes) || f.Filename != "uuid-payroll.xml" || f.ContentType != "application/xml" {
		t.Fatalf("Payroll.DownloadXML (raw) failed: %+v err=%v", f, err)
	}

	// Payroll base64 JSON fallback
	payrollMode = "base64"
	f, err = client.Payroll.DownloadXML(ctx, "pay_1")
	if err != nil || !bytes.Equal(f.Data, xmlBytes) || f.Filename != "payroll-b64.xml" {
		t.Fatalf("Payroll.DownloadXML (base64) failed: %+v err=%v", f, err)
	}

	f, err = client.SatBulkDownload.DownloadPackageZIP(ctx, "pkg_1")
	if err != nil || !bytes.Equal(f.Data, zipBytes) || f.ContentType != "application/zip" {
		t.Fatalf("SatBulkDownload.DownloadPackageZIP failed: %+v err=%v", f, err)
	}

	f, err = client.SatBulkDownload.DownloadSatPDF(ctx, "uuid-123")
	if err != nil || !bytes.Equal(f.Data, pdfBytes) || f.Filename != "uuid-123.pdf" {
		t.Fatalf("SatBulkDownload.DownloadSatPDF failed: %+v err=%v", f, err)
	}
}

func jsonResp(v any) *http.Response {
	b, _ := json.Marshal(v)
	return &http.Response{
		StatusCode: http.StatusOK,
		Header:     http.Header{"Content-Type": []string{"application/json"}},
		Body:       io.NopCloser(bytes.NewReader(b)),
	}
}
