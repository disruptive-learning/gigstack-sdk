package main

import (
	"context"
	"errors"
	"fmt"
	"log"
	"os"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func main() {
	client, err := gigstack.NewClient(
		gigstack.WithAPIKey(os.Getenv("GIGSTACK_API_KEY")),
	)
	if err != nil {
		log.Fatalf("init client: %v", err)
	}

	ctx := context.Background()
	raw, err := client.Invoices.CreateIncome(ctx, gigstack.Params{
		"client":          "cli_123456789",
		"payment_form":    "03",
		"payment_method":  "PUE",
		"use":             "G03",
		"currency":        "MXN",
		"idempotency_key": "inv-income-example-001",
		"items": []gigstack.Params{
			{
				"description": "Software subscription",
				"product_key": "81112500",
				"unit_key":    "E48",
				"quantity":    1,
				"unit_price":  1500.00,
			},
		},
	})
	if err != nil {
		var valErr *gigstack.ValidationError
		if errors.As(err, &valErr) {
			log.Fatalf("validation error [%s]: %s (details: %v)", valErr.Code, valErr.Message, valErr.Details)
		}
		log.Fatalf("create income invoice: %v", err)
	}

	inv, err := gigstack.Decode[gigstack.Invoice](raw)
	if err != nil {
		log.Fatalf("decode invoice: %v", err)
	}
	fmt.Printf("Stamped invoice %s (UUID=%s, total=%.2f %s)\n", inv.ID, inv.UUID, inv.Total, inv.Currency)
}
