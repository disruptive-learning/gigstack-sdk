package gigstack

import (
	"encoding/json"
	"fmt"
	"net/http"
)

// Params represents flexible query parameters or JSON request body fields.
type Params map[string]any

// Object represents a dynamic JSON object returned by the gigstack API v2.
type Object map[string]any

// String returns the string value at key, or "" if absent or not a string.
func (o Object) String(key string) string {
	if o == nil {
		return ""
	}
	v, _ := o[key].(string)
	return v
}

// Bool returns the boolean value at key, or false if absent or not a bool.
func (o Object) Bool(key string) bool {
	if o == nil {
		return false
	}
	v, _ := o[key].(bool)
	return v
}

// Float returns the float64 value at key, or 0 if absent or not numeric.
func (o Object) Float(key string) float64 {
	if o == nil {
		return 0
	}
	switch n := o[key].(type) {
	case float64:
		return n
	case float32:
		return float64(n)
	case int:
		return float64(n)
	case int64:
		return float64(n)
	case json.Number:
		f, _ := n.Float64()
		return f
	default:
		return 0
	}
}

// Int returns the int value at key, or 0 if absent or not numeric.
func (o Object) Int(key string) int {
	return int(o.Float(key))
}

// Object returns a nested Object at key, or nil if absent.
func (o Object) Object(key string) Object {
	if o == nil {
		return nil
	}
	switch m := o[key].(type) {
	case Object:
		return m
	case map[string]any:
		return Object(m)
	default:
		return nil
	}
}

// Slice returns a nested []any at key, or nil if absent.
func (o Object) Slice(key string) []any {
	if o == nil {
		return nil
	}
	s, _ := o[key].([]any)
	return s
}

// Decode marshals the Object and unmarshals it into dst (typically a pointer to a domain struct).
func (o Object) Decode(dst any) error {
	return DecodeInto(o, dst)
}

// AsObject converts a dynamic API result into an Object when it is a JSON map.
func AsObject(v any) (Object, bool) {
	switch m := v.(type) {
	case Object:
		return m, true
	case map[string]any:
		return Object(m), true
	default:
		return nil, false
	}
}

// Decode converts any API response value into a strongly typed Go struct T.
func Decode[T any](v any) (T, error) {
	var zero T
	if err := DecodeInto(v, &zero); err != nil {
		return zero, err
	}
	return zero, nil
}

// DecodeInto converts any API response value into dst via JSON round-trip.
func DecodeInto(v any, dst any) error {
	if v == nil {
		return fmt.Errorf("gigstack: cannot decode nil value")
	}
	raw, err := json.Marshal(v)
	if err != nil {
		return fmt.Errorf("gigstack: marshal for decode: %w", err)
	}
	if err := json.Unmarshal(raw, dst); err != nil {
		return fmt.Errorf("gigstack: unmarshal decoded value: %w", err)
	}
	return nil
}

// RawResponse represents the unparsed HTTP response returned by Client.RawRequest.
type RawResponse struct {
	StatusCode int
	Headers    http.Header
	Body       []byte
	Data       any
}

// Address represents a Mexican fiscal or mailing address.
type Address struct {
	Street       string `json:"street,omitempty"`
	Exterior     string `json:"exterior,omitempty"`
	Interior     string `json:"interior,omitempty"`
	Neighborhood string `json:"neighborhood,omitempty"`
	City         string `json:"city,omitempty"`
	Municipality string `json:"municipality,omitempty"`
	State        string `json:"state,omitempty"`
	Zip          string `json:"zip,omitempty"`
	Country      string `json:"country,omitempty"`
}

// Customer represents a gigstack client/customer resource (/v2/clients).
type Customer struct {
	ID        string         `json:"id,omitempty"`
	Name      string         `json:"name,omitempty"`
	Company   string         `json:"company,omitempty"`
	Email     string         `json:"email,omitempty"`
	Phone     string         `json:"phone,omitempty"`
	TaxID     string         `json:"tax_id,omitempty"`
	TaxSystem string         `json:"tax_system,omitempty"`
	Address   *Address       `json:"address,omitempty"`
	Metadata  map[string]any `json:"metadata,omitempty"`
	Livemode  bool           `json:"livemode,omitempty"`
	CreatedAt any            `json:"created_at,omitempty"`
	UpdatedAt any            `json:"updated_at,omitempty"`
}

// InvoiceItem represents a line item on a CFDI invoice.
type InvoiceItem struct {
	Description string  `json:"description,omitempty"`
	ProductKey  string  `json:"product_key,omitempty"`
	UnitKey     string  `json:"unit_key,omitempty"`
	UnitName    string  `json:"unit_name,omitempty"`
	Quantity    float64 `json:"quantity,omitempty"`
	UnitPrice   float64 `json:"unit_price,omitempty"`
	Discount    float64 `json:"discount,omitempty"`
	Subtotal    float64 `json:"subtotal,omitempty"`
	Total       float64 `json:"total,omitempty"`
	Taxability  string  `json:"taxability,omitempty"`
}

// Invoice represents a gigstack CFDI invoice (/v2/invoices).
type Invoice struct {
	ID            string         `json:"id,omitempty"`
	UUID          string         `json:"uuid,omitempty"`
	Type          string         `json:"type,omitempty"`
	Status        string         `json:"status,omitempty"`
	Series        string         `json:"series,omitempty"`
	Folio         any            `json:"folio,omitempty"`
	Currency      string         `json:"currency,omitempty"`
	Subtotal      float64        `json:"subtotal,omitempty"`
	Total         float64        `json:"total,omitempty"`
	PaymentForm   string         `json:"payment_form,omitempty"`
	PaymentMethod string         `json:"payment_method,omitempty"`
	Use           string         `json:"use,omitempty"`
	Client        any            `json:"client,omitempty"`
	Items         []InvoiceItem  `json:"items,omitempty"`
	Livemode      bool           `json:"livemode,omitempty"`
	Metadata      map[string]any `json:"metadata,omitempty"`
	CreatedAt     any            `json:"created_at,omitempty"`
}

// Payment represents a gigstack payment record (/v2/payments).
type Payment struct {
	ID          string         `json:"id,omitempty"`
	Status      string         `json:"status,omitempty"`
	Amount      float64        `json:"amount,omitempty"`
	Currency    string         `json:"currency,omitempty"`
	PaymentForm string         `json:"payment_form,omitempty"`
	Client      any            `json:"client,omitempty"`
	Description string         `json:"description,omitempty"`
	Livemode    bool           `json:"livemode,omitempty"`
	Metadata    map[string]any `json:"metadata,omitempty"`
	CreatedAt   any            `json:"created_at,omitempty"`
}

// Receipt represents a gigstack receipt (/v2/receipts).
type Receipt struct {
	ID        string         `json:"id,omitempty"`
	Status    string         `json:"status,omitempty"`
	Total     float64        `json:"total,omitempty"`
	Currency  string         `json:"currency,omitempty"`
	Client    any            `json:"client,omitempty"`
	Livemode  bool           `json:"livemode,omitempty"`
	Metadata  map[string]any `json:"metadata,omitempty"`
	CreatedAt any            `json:"created_at,omitempty"`
}

// Service represents a gigstack service/product catalog entry (/v2/services).
type Service struct {
	ID          string         `json:"id,omitempty"`
	Name        string         `json:"name,omitempty"`
	Description string         `json:"description,omitempty"`
	ProductKey  string         `json:"product_key,omitempty"`
	UnitKey     string         `json:"unit_key,omitempty"`
	UnitPrice   float64        `json:"unit_price,omitempty"`
	Currency    string         `json:"currency,omitempty"`
	Livemode    bool           `json:"livemode,omitempty"`
	Metadata    map[string]any `json:"metadata,omitempty"`
}

// Team represents a gigstack team / issuer account (/v2/teams).
type Team struct {
	ID           string         `json:"id,omitempty"`
	Name         string         `json:"name,omitempty"`
	TaxID        string         `json:"tax_id,omitempty"`
	TaxSystem    string         `json:"tax_system,omitempty"`
	IsMasterTeam bool           `json:"isMasterTeam,omitempty"`
	Metadata     map[string]any `json:"metadata,omitempty"`
}

// User represents a gigstack user (/v2/users).
type User struct {
	ID    string `json:"id,omitempty"`
	Name  string `json:"name,omitempty"`
	Email string `json:"email,omitempty"`
	Role  string `json:"role,omitempty"`
}

// Webhook represents a gigstack webhook endpoint configuration (/v2/webhooks).
type Webhook struct {
	ID       string   `json:"id,omitempty"`
	URL      string   `json:"url,omitempty"`
	Events   []string `json:"events,omitempty"`
	Version  string   `json:"version,omitempty"`
	Mode     string   `json:"mode,omitempty"`
	Enabled  bool     `json:"enabled,omitempty"`
	Secret   string   `json:"secret,omitempty"`
	Livemode bool     `json:"livemode,omitempty"`
}

// Retention represents a CFDI retention document (/v2/retentions).
type Retention struct {
	ID        string  `json:"id,omitempty"`
	UUID      string  `json:"uuid,omitempty"`
	Status    string  `json:"status,omitempty"`
	Total     float64 `json:"total,omitempty"`
	Livemode  bool    `json:"livemode,omitempty"`
	CreatedAt any     `json:"created_at,omitempty"`
}

// PayrollReceipt represents a CFDI payroll receipt (/v2/payroll/receipts).
type PayrollReceipt struct {
	ID        string  `json:"id,omitempty"`
	UUID      string  `json:"uuid,omitempty"`
	Status    string  `json:"status,omitempty"`
	Total     float64 `json:"total,omitempty"`
	Livemode  bool    `json:"livemode,omitempty"`
	CreatedAt any     `json:"created_at,omitempty"`
}

// Document represents a stored document (/v2/documents).
type Document struct {
	ID        string `json:"id,omitempty"`
	Name      string `json:"name,omitempty"`
	Type      string `json:"type,omitempty"`
	Status    string `json:"status,omitempty"`
	CreatedAt any    `json:"created_at,omitempty"`
}

// APIKey represents a gigstack API credential (/v2/api-keys).
type APIKey struct {
	KeyID     string `json:"keyid,omitempty"`
	ID        string `json:"id,omitempty"`
	Type      string `json:"type,omitempty"`
	Team      string `json:"team,omitempty"`
	Livemode  bool   `json:"livemode,omitempty"`
	Valid     bool   `json:"valid,omitempty"`
	Timestamp any    `json:"timestamp,omitempty"`
}

// OAuthToken represents an OAuth 2.0 token exchange or refresh response (/v2/oauth2/token).
type OAuthToken struct {
	AccessToken     string `json:"access_token,omitempty"`
	AccessTokenTest string `json:"access_token_test,omitempty"`
	TokenType       string `json:"token_type,omitempty"`
	RefreshToken    string `json:"refresh_token,omitempty"`
	ExpiresIn       int    `json:"expires_in,omitempty"`
}

// HealthStatus represents a /v2/{module}/health response.
type HealthStatus struct {
	Status string `json:"status,omitempty"`
	Module string `json:"module,omitempty"`
}
