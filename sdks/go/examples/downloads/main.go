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
	invoiceID := os.Getenv("GIGSTACK_INVOICE_ID")
	if invoiceID == "" {
		invoiceID = "inv_example_123"
	}

	pdf, err := client.Invoices.DownloadPDF(ctx, invoiceID)
	if err != nil {
		log.Fatalf("download PDF: %v", err)
	}
	fmt.Printf("Downloaded %s (%s, %d bytes)\n", pdf.Filename, pdf.ContentType, len(pdf.Data))

	xmlFile, err := client.Invoices.DownloadXML(ctx, invoiceID)
	if err != nil {
		log.Fatalf("download XML: %v", err)
	}
	fmt.Printf("Downloaded %s (%s, %d bytes)\n", xmlFile.Filename, xmlFile.ContentType, len(xmlFile.Data))
}
