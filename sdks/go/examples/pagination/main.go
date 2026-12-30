package main

import (
	"context"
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
	iter := client.Invoices.ListIncomeAutoPaging(ctx, gigstack.Params{
		"limit": 25,
	})

	count := 0
	for iter.Next() {
		inv := iter.Current()
		count++
		fmt.Printf("[%d] %s status=%s total=%.2f\n", count, inv.String("id"), inv.String("status"), inv.Float("total"))
	}
	if err := iter.Err(); err != nil {
		log.Fatalf("auto-paging failed: %v", err)
	}
	fmt.Printf("Iterated %d total invoices.\n", count)
}
