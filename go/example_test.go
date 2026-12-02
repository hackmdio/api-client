package hackmd_test

import (
	"context"
	"errors"
	"fmt"
	"log"
	"net/http"
	"os"
	"time"

	"github.com/oapi-codegen/nullable"

	hackmd "github.com/hackmdio/api-client/go"
)

func Example() {
	ctx := context.Background()
	client, err := hackmd.New(os.Getenv("HACKMD_ACCESS_TOKEN"))
	if err != nil {
		log.Fatal(err)
	}

	me, err := client.GetMeWithResponse(ctx)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(me.JSON200.Name)

	title, content := "Hello", "# Hi"
	created, err := client.CreateNoteFromOptions(ctx, hackmd.CreateNoteOptions{Title: &title, Content: &content})
	if err != nil {
		log.Fatal(err)
	}
	noteID := created.JSON201.Id

	// Clear the description; fields left unset are not changed.
	_, err = client.UpdateNoteWithResponse(ctx, noteID, hackmd.UpdateNoteJSONRequestBody{
		Description: nullable.NewNullNullable[string](),
	})
	var apiErr *hackmd.APIError
	if errors.As(err, &apiErr) {
		log.Fatalf("HTTP %d", apiErr.StatusCode)
	}
}

func ExampleNew_options() {
	client, err := hackmd.New(os.Getenv("HACKMD_ACCESS_TOKEN"),
		hackmd.BaseURL("https://hackmd.example.com/api/v1"),
		hackmd.HTTPClient(&http.Client{Timeout: 10 * time.Second}),
		hackmd.Retries(3, 100*time.Millisecond),
	)
	if err != nil {
		log.Fatal(err)
	}
	_ = client
}

func ExampleClientWithResponses_GetNoteWithResponse_etag() {
	ctx := context.Background()
	client, _ := hackmd.New(os.Getenv("HACKMD_ACCESS_TOKEN"))

	first, err := client.GetNoteWithResponse(ctx, "note-id", nil)
	if err != nil {
		log.Fatal(err)
	}
	etag := first.HTTPResponse.Header.Get("ETag")

	again, err := client.GetNoteWithResponse(ctx, "note-id", &hackmd.GetNoteParams{IfNoneMatch: &etag})
	if err != nil {
		log.Fatal(err)
	}
	if again.StatusCode() == http.StatusNotModified {
		fmt.Println("unchanged")
	}
}
