package main

import (
	"fmt"
	"io"
	"log"
	"net/http"
	"os"

	gigstack "github.com/disruptive-learning/gigstack-sdk/sdks/go"
)

func main() {
	secret := os.Getenv("GIGSTACK_WEBHOOK_SECRET")
	http.HandleFunc("/webhooks/gigstack", func(w http.ResponseWriter, r *http.Request) {
		body, err := io.ReadAll(r.Body)
		if err != nil {
			http.Error(w, "failed to read body", http.StatusBadRequest)
			return
		}

		// Verify standard Svix-style (full whsec_ secret) or legacy X-Gigstack-Signature.
		event, err := gigstack.ConstructEvent(body, r.Header, secret)
		if err != nil {
			http.Error(w, "invalid webhook signature", http.StatusUnauthorized)
			return
		}

		fmt.Printf("Received gigstack event %s (id=%s, livemode=%v)\n", event.EventName(), event.ID, event.Livemode)
		w.WriteHeader(http.StatusOK)
	})

	log.Println("Listening on :8080 for gigstack webhooks")
	log.Fatal(http.ListenAndServe(":8080", nil))
}
