// Package gigstack provides the official Go SDK for the gigstack API v2.
//
// The SDK has zero external dependencies and uses only the Go standard library.
// It covers all 378 public API v2 endpoints across 30 resource namespaces,
// including automatic pagination across all four API v2 pagination styles,
// typed error handling with errors.As support, safe bounded retries, webhook
// signature verification (both standard Svix-style and legacy schemes),
// multipart file uploads, and binary PDF/XML/ZIP download helpers.
//
// Quick start:
//
//	client, err := gigstack.NewClient(
//		gigstack.WithAPIKey(os.Getenv("GIGSTACK_API_KEY")),
//	)
//	if err != nil {
//		log.Fatal(err)
//	}
//
//	page, err := client.Clients.List(ctx, gigstack.Params{"limit": 10})
//	if err != nil {
//		log.Fatal(err)
//	}
//	for _, item := range page.Data {
//		fmt.Println(item.String("id"), item.String("name"))
//	}
package gigstack
