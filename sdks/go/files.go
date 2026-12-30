package gigstack

import (
	"bytes"
	"context"
	"encoding/base64"
	"encoding/json"
	"fmt"
	"mime"
	"mime/multipart"
	"net/http"
	"net/textproto"
	"sort"
	"strings"
)

// FileUpload represents a file to send in a multipart/form-data request.
type FileUpload struct {
	Filename    string
	Content     []byte
	ContentType string
}

// MultipartForm explicitly describes text fields and file parts for multipart upload endpoints.
// Callers may pass either *MultipartForm / MultipartForm or Params (where FileUpload values
// are sent as file parts and other values are sent as form fields).
type MultipartForm struct {
	Fields map[string]string
	Files  map[string]FileUpload
}

// BinaryFile represents a downloaded binary document (PDF, XML, or ZIP).
type BinaryFile struct {
	Data        []byte
	Filename    string
	ContentType string
}

// DownloadURLItem represents a single signed download URL entry returned by ?delivery=download.
type DownloadURLItem struct {
	URL         string `json:"url,omitempty"`
	Filename    string `json:"filename,omitempty"`
	ContentType string `json:"type,omitempty"`
	ExpiresAt   any    `json:"expires_at,omitempty"`
}

// DownloadURLs wraps signed download URLs returned by Invoices.GetDownloadURLs.
type DownloadURLs struct {
	Files []DownloadURLItem
	Raw   any
}

// buildMultipartBody serializes *MultipartForm, MultipartForm, Params, or map[string]any
// into a multipart/form-data payload and returns the bytes and Content-Type header (with boundary).
func buildMultipartBody(input any) ([]byte, string, error) {
	fields := map[string]string{}
	files := map[string]FileUpload{}

	switch v := input.(type) {
	case nil:
		// Empty multipart form
	case *MultipartForm:
		if v != nil {
			for k, val := range v.Fields {
				fields[k] = val
			}
			for k, f := range v.Files {
				files[k] = f
			}
		}
	case MultipartForm:
		for k, val := range v.Fields {
			fields[k] = val
		}
		for k, f := range v.Files {
			files[k] = f
		}
	case Params:
		for k, val := range v {
			addMultipartValue(k, val, fields, files)
		}
	case map[string]any:
		for k, val := range v {
			addMultipartValue(k, val, fields, files)
		}
	default:
		return nil, "", &ValidationError{
			baseErr: baseErr{
				Message: fmt.Sprintf("unsupported multipart payload type %T (expected gigstack.Params or *gigstack.MultipartForm)", input),
				Code:    "invalid_multipart_body",
			},
		}
	}

	var buf bytes.Buffer
	writer := multipart.NewWriter(&buf)

	// Write text fields in sorted key order for determinism.
	fieldKeys := make([]string, 0, len(fields))
	for k := range fields {
		fieldKeys = append(fieldKeys, k)
	}
	sort.Strings(fieldKeys)
	for _, k := range fieldKeys {
		if err := writer.WriteField(k, fields[k]); err != nil {
			return nil, "", fmt.Errorf("gigstack: write multipart field %q: %w", k, err)
		}
	}

	// Write file parts in sorted key order for determinism.
	fileKeys := make([]string, 0, len(files))
	for k := range files {
		fileKeys = append(fileKeys, k)
	}
	sort.Strings(fileKeys)
	for _, k := range fileKeys {
		f := files[k]
		filename := f.Filename
		if filename == "" {
			filename = k
		}
		ct := f.ContentType
		if ct == "" {
			ct = "application/octet-stream"
		}
		h := make(textproto.MIMEHeader)
		h.Set("Content-Disposition", fmt.Sprintf(`form-data; name=%q; filename=%q`, k, filename))
		h.Set("Content-Type", ct)
		part, err := writer.CreatePart(h)
		if err != nil {
			return nil, "", fmt.Errorf("gigstack: create multipart file %q: %w", k, err)
		}
		if _, err := part.Write(f.Content); err != nil {
			return nil, "", fmt.Errorf("gigstack: write multipart file %q: %w", k, err)
		}
	}

	if err := writer.Close(); err != nil {
		return nil, "", fmt.Errorf("gigstack: close multipart writer: %w", err)
	}

	return buf.Bytes(), writer.FormDataContentType(), nil
}

func addMultipartValue(k string, val any, fields map[string]string, files map[string]FileUpload) {
	if val == nil {
		return
	}
	switch fv := val.(type) {
	case FileUpload:
		files[k] = fv
	case *FileUpload:
		if fv != nil {
			files[k] = *fv
		}
	case []byte:
		files[k] = FileUpload{Filename: k, Content: fv, ContentType: "application/octet-stream"}
	case string:
		fields[k] = fv
	default:
		fields[k] = fmt.Sprint(fv)
	}
}

// DownloadPDF downloads and base64-decodes the PDF for an invoice.
func (r *InvoicesResource) DownloadPDF(ctx context.Context, id string, opts ...RequestOption) (*BinaryFile, error) {
	res, err := r.GetFiles(ctx, id, Params{"file_type": "pdf"}, opts...)
	if err != nil {
		return nil, err
	}
	return extractBase64File(res, fmt.Sprintf("invoice-%s.pdf", id), "application/pdf")
}

// DownloadXML downloads and base64-decodes the XML for an invoice.
func (r *InvoicesResource) DownloadXML(ctx context.Context, id string, opts ...RequestOption) (*BinaryFile, error) {
	res, err := r.GetFiles(ctx, id, Params{"file_type": "xml"}, opts...)
	if err != nil {
		return nil, err
	}
	return extractBase64File(res, fmt.Sprintf("invoice-%s.xml", id), "application/xml")
}

// GetDownloadURLs fetches short-lived private signed download URLs for an invoice's files.
func (r *InvoicesResource) GetDownloadURLs(ctx context.Context, id string, opts ...RequestOption) (*DownloadURLs, error) {
	res, err := r.GetFiles(ctx, id, Params{"delivery": "download"}, opts...)
	if err != nil {
		return nil, err
	}
	out := &DownloadURLs{Raw: res}
	switch v := res.(type) {
	case []any:
		out.Files = parseDownloadURLItems(v)
	case map[string]any:
		if arr, ok := v["files"].([]any); ok {
			out.Files = parseDownloadURLItems(arr)
		} else if arr, ok := v["data"].([]any); ok {
			out.Files = parseDownloadURLItems(arr)
		} else if _, hasURL := v["url"]; hasURL {
			out.Files = parseDownloadURLItems([]any{v})
		}
	}
	return out, nil
}

// DownloadPDF downloads and base64-decodes the PDF for a retention document.
func (r *RetentionsResource) DownloadPDF(ctx context.Context, id string, opts ...RequestOption) (*BinaryFile, error) {
	res, err := r.GetFiles(ctx, id, Params{"file_type": "pdf"}, opts...)
	if err != nil {
		return nil, err
	}
	return extractBase64File(res, fmt.Sprintf("retention-%s.pdf", id), "application/pdf")
}

// DownloadXML downloads and base64-decodes the XML for a retention document.
func (r *RetentionsResource) DownloadXML(ctx context.Context, id string, opts ...RequestOption) (*BinaryFile, error) {
	res, err := r.GetFiles(ctx, id, Params{"file_type": "xml"}, opts...)
	if err != nil {
		return nil, err
	}
	return extractBase64File(res, fmt.Sprintf("retention-%s.xml", id), "application/xml")
}

// DownloadXML downloads the XML for a payroll receipt.
// It requests ?type=xml&format=raw and supports both raw application/xml bytes
// and JSON base64-encoded responses.
func (r *PayrollResource) DownloadXML(ctx context.Context, id string, opts ...RequestOption) (*BinaryFile, error) {
	path, err := interpolatePath("/payroll/receipts/{id}/files", map[string]string{"id": id})
	if err != nil {
		return nil, err
	}
	rawResp, err := r.client.doRaw(ctx, requestSpec{
		method:      http.MethodGet,
		path:        path,
		query:       Params{"type": "xml", "format": "raw"},
		auth:        "bearer",
		unwrapMode:  "raw",
		contentType: "",
	}, opts...)
	if err != nil {
		return nil, err
	}

	ct := rawResp.Headers.Get("Content-Type")
	filename := parseFilenameFromHeader(rawResp.Headers.Get("Content-Disposition"))
	if filename == "" {
		filename = fmt.Sprintf("payroll-%s.xml", id)
	}

	if strings.Contains(strings.ToLower(ct), "application/json") || (len(bytes.TrimSpace(rawResp.Body)) > 0 && bytes.TrimSpace(rawResp.Body)[0] == '{') {
		var parsed any
		if json.Unmarshal(rawResp.Body, &parsed) == nil {
			if obj, ok := parsed.(map[string]any); ok {
				if data, exists := obj["data"]; exists {
					parsed = data
				}
			}
			return extractBase64File(parsed, filename, "application/xml")
		}
	}

	if ct == "" {
		ct = "application/xml"
	} else if mediaType, _, err := mime.ParseMediaType(ct); err == nil {
		ct = mediaType
	}
	return &BinaryFile{
		Data:        rawResp.Body,
		Filename:    filename,
		ContentType: ct,
	}, nil
}

// DownloadPackageZIP downloads and base64-decodes a SAT bulk download ZIP package.
func (r *SatBulkDownloadResource) DownloadPackageZIP(ctx context.Context, packageID string, opts ...RequestOption) (*BinaryFile, error) {
	res, err := r.RetrievePackage(ctx, packageID, opts...)
	if err != nil {
		return nil, err
	}
	return extractBase64File(res, fmt.Sprintf("package-%s.zip", packageID), "application/zip")
}

// DownloadSatPDF generates and base64-decodes a PDF for a downloaded SAT CFDI by UUID.
func (r *SatBulkDownloadResource) DownloadSatPDF(ctx context.Context, uuid string, opts ...RequestOption) (*BinaryFile, error) {
	res, err := r.GenerateSatPdf(ctx, uuid, nil, opts...)
	if err != nil {
		return nil, err
	}
	if m, ok := res.(map[string]any); ok {
		if pdfB64, ok := m["pdf"].(string); ok && pdfB64 != "" {
			decoded, err := decodeBase64Payload(pdfB64)
			if err != nil {
				return nil, &APIError{baseErr: baseErr{Message: fmt.Sprintf("invalid base64 PDF payload: %v", err), Err: err}}
			}
			filename := fmt.Sprintf("%s.pdf", uuid)
			if fn, ok := m["filename"].(string); ok && fn != "" {
				filename = fn
			}
			return &BinaryFile{
				Data:        decoded,
				Filename:    filename,
				ContentType: "application/pdf",
			}, nil
		}
	}
	return extractBase64File(res, fmt.Sprintf("%s.pdf", uuid), "application/pdf")
}

func extractBase64File(res any, defaultFilename, defaultContentType string) (*BinaryFile, error) {
	var entry map[string]any

	switch v := res.(type) {
	case []any:
		for _, item := range v {
			if m, ok := item.(map[string]any); ok {
				entry = m
				break
			}
		}
	case map[string]any:
		if filesArr, ok := v["files"].([]any); ok && len(filesArr) > 0 {
			if m, ok := filesArr[0].(map[string]any); ok {
				entry = m
			}
		} else {
			entry = v
		}
	}

	if entry == nil {
		return nil, &NotFoundError{
			baseErr: baseErr{
				Message: "file content not found in API response",
				Code:    "file_not_found",
			},
		}
	}

	b64, _ := entry["content"].(string)
	if b64 == "" {
		b64, _ = entry["pdf"].(string)
	}
	if b64 == "" {
		b64, _ = entry["xml"].(string)
	}
	if b64 == "" {
		return nil, &NotFoundError{
			baseErr: baseErr{
				Message: "base64 file content missing from API response",
				Code:    "file_not_found",
			},
		}
	}

	decoded, err := decodeBase64Payload(b64)
	if err != nil {
		return nil, &APIError{
			baseErr: baseErr{
				Message: fmt.Sprintf("failed to decode base64 file content: %v", err),
				Err:     err,
			},
		}
	}

	filename := defaultFilename
	if fn, ok := entry["filename"].(string); ok && fn != "" {
		filename = fn
	}
	ct := defaultContentType
	if t, ok := entry["type"].(string); ok && t != "" {
		ct = t
	} else if t, ok := entry["content_type"].(string); ok && t != "" {
		ct = t
	}

	return &BinaryFile{
		Data:        decoded,
		Filename:    filename,
		ContentType: ct,
	}, nil
}

func decodeBase64Payload(s string) ([]byte, error) {
	cleaned := strings.TrimSpace(s)
	// Strip optional data URI prefix if present (e.g. data:application/pdf;base64,...)
	if idx := strings.Index(cleaned, ";base64,"); idx >= 0 {
		cleaned = cleaned[idx+len(";base64,"):]
	}
	if b, err := base64.StdEncoding.DecodeString(cleaned); err == nil {
		return b, nil
	}
	return base64.RawStdEncoding.DecodeString(cleaned)
}

func parseDownloadURLItems(arr []any) []DownloadURLItem {
	items := make([]DownloadURLItem, 0, len(arr))
	for _, raw := range arr {
		m, ok := raw.(map[string]any)
		if !ok {
			continue
		}
		item := DownloadURLItem{
			ExpiresAt: m["expires_at"],
		}
		if u, ok := m["url"].(string); ok {
			item.URL = u
		} else if u, ok := m["download_url"].(string); ok {
			item.URL = u
		}
		if fn, ok := m["filename"].(string); ok {
			item.Filename = fn
		}
		if ct, ok := m["type"].(string); ok {
			item.ContentType = ct
		} else if ct, ok := m["content_type"].(string); ok {
			item.ContentType = ct
		}
		items = append(items, item)
	}
	return items
}

func parseFilenameFromHeader(disposition string) string {
	if disposition == "" {
		return ""
	}
	_, params, err := mime.ParseMediaType(disposition)
	if err != nil {
		return ""
	}
	return params["filename"]
}
