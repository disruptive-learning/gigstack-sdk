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
		log.Fatalf("init gigstack client: %v", err)
	}

	ctx := context.Background()
	page, err := client.Clients.List(ctx, gigstack.Params{"limit": 10})
	if err != nil {
		log.Fatalf("list clients: %v", err)
	}

	fmt.Printf("Retrieved %d client(s)\n", len(page.Data))
	for _, item := range page.Data {
		fmt.Printf("- %s: %s (%s)\n", item.String("id"), item.String("name"), item.String("tax_id"))
	}
}
