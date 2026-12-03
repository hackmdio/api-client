# HackMD API client for Go

> **Experimental.** No tagged release yet. The API may change.

Go client for the [HackMD API](https://api.hackmd.io/v1/docs), generated from the
[OpenAPI spec](../spec/hackmd-openapi.json) with
[oapi-codegen](https://github.com/oapi-codegen/oapi-codegen).
Create an access token in the [developer portal](https://hackmd.io/@docs/developer-portal).

## Install

```bash
go get github.com/hackmdio/api-client/go
```

The package name is `hackmd`.

## Usage

```go
package main

import (
	"context"
	"fmt"
	"log"
	"os"

	hackmd "github.com/hackmdio/api-client/go"
)

func main() {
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
	fmt.Println(created.JSON201.Id)
}
```

- Every operation is a `<OperationId>WithResponse` method on `*hackmd.ClientWithResponses`. The
  response has the parsed body in `JSON200`/`JSON201`/..., the raw `Body`, and `HTTPResponse` for
  headers such as `ETag`.
- Create notes with `CreateNoteFromOptions` / `CreateTeamNoteFromOptions`, and upload images with
  `UploadNoteImageFile(ctx, noteID, "a.png", "image/png", reader)`.
- Nullable request fields use `nullable.Nullable[T]` from
  [`github.com/oapi-codegen/nullable`](https://github.com/oapi-codegen/nullable): leave a field
  unset to keep the value, or set `nullable.NewNullNullable[string]()` to send `null` and clear it.
- For conditional reads, pass `&hackmd.GetNoteParams{IfNoneMatch: &etag}`; a 304 response has
  `StatusCode() == 304` and no `JSON200`.

### Options, errors and retries

```go
client, err := hackmd.New(token,
	hackmd.BaseURL("https://hackmd.example.com/api/v1"), // self-hosted HackMD
	hackmd.HTTPClient(&http.Client{Timeout: 10 * time.Second}),
	hackmd.Retries(3, 100*time.Millisecond),
)
```

- 4xx and 5xx responses return `*hackmd.APIError` (use `errors.As`), with `StatusCode`, `Header`,
  `Body`, and `RateLimit` for 429. The error message never includes the body. Pass
  `hackmd.RawErrors()` to get those responses back with their `JSON4xx` fields set instead.
- GET, HEAD, OPTIONS, PUT and DELETE are retried after network errors, 429 and 5xx, with
  exponential backoff. Retries stop when `x-ratelimit-userremaining` reaches 0. POST and PATCH are
  never retried. `hackmd.Retries(0, 0)` disables retries.

## Development

```bash
go generate ./...   # regenerate hackmd.gen.go from ../spec/hackmd-openapi.json
go vet ./...
go test ./...
```

Live E2E tests are behind the `e2e` build tag and skip without a token:

```bash
HACKMD_ACCESS_TOKEN=... go test -tags e2e -run Live -v .                        # read-only
HACKMD_ACCESS_TOKEN=... HACKMD_E2E_MUTATIONS=1 go test -tags e2e -run Live -v . # writes
```

Use a dedicated account. Deleted notes stay in trash, and uploaded images may remain.

`hackmd.gen.go` is generated and committed; do not edit it by hand. Go-only spec fixes are in
`overlay.yaml` (an [OpenAPI Overlay](https://spec.openapis.org/overlay/latest.html)). The
generator version is pinned with the `tool` directive in `go.mod`.

Releases will use `go/vX.Y.Z` tags, as Go requires for a module in a subdirectory.
