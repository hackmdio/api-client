//go:build e2e

// Live E2E against a real HackMD API. Excluded from normal builds; run with
//
//	HACKMD_ACCESS_TOKEN=... go test -tags e2e -run Live -v .
//	HACKMD_E2E_MUTATIONS=1 ... # also create/update/delete notes and folders
//
// Use a dedicated account. Created notes go to trash; uploaded images may remain.
package hackmd_test

import (
	"context"
	"errors"
	"fmt"
	"net/http"
	"os"
	"strings"
	"testing"
	"time"

	"github.com/oapi-codegen/nullable"

	hackmd "github.com/hackmdio/api-client/go"
)

func liveClient(t *testing.T) *hackmd.ClientWithResponses {
	t.Helper()
	token := strings.TrimSpace(os.Getenv("HACKMD_ACCESS_TOKEN"))
	if token == "" {
		t.Skip("set HACKMD_ACCESS_TOKEN to run live tests")
	}
	opts := []hackmd.Option{hackmd.Retries(2, 250*time.Millisecond)}
	if endpoint := strings.TrimSpace(os.Getenv("HACKMD_API_ENDPOINT")); endpoint != "" {
		opts = append(opts, hackmd.BaseURL(endpoint))
	}
	client, err := hackmd.New(token, opts...)
	if err != nil {
		t.Fatal(err)
	}
	return client
}

func requireMutations(t *testing.T) {
	t.Helper()
	if os.Getenv("HACKMD_E2E_MUTATIONS") != "1" {
		t.Skip("set HACKMD_E2E_MUTATIONS=1 to enable writes")
	}
}

func isNotFound(err error) bool {
	var apiErr *hackmd.APIError
	return errors.As(err, &apiErr) && apiErr.StatusCode == http.StatusNotFound
}

func TestLiveReads(t *testing.T) {
	client := liveClient(t)
	ctx := context.Background()

	me, err := client.GetMeWithResponse(ctx)
	if err != nil {
		t.Fatal(err)
	}
	if me.JSON200 == nil || me.JSON200.UserPath == "" {
		t.Fatalf("GetMe: no user in %s", me.Status())
	}
	notes, err := client.ListNotesWithResponse(ctx)
	if err != nil || notes.JSON200 == nil {
		t.Fatalf("ListNotes: %v", err)
	}
	teams, err := client.ListTeamsWithResponse(ctx)
	if err != nil || teams.JSON200 == nil {
		t.Fatalf("ListTeams: %v", err)
	}
	limit := 7.0
	history, err := client.GetHistoryWithResponse(ctx, &hackmd.GetHistoryParams{Limit: &limit})
	if err != nil || history.JSON200 == nil {
		t.Fatalf("GetHistory: %v", err)
	}
	if os.Getenv("HACKMD_E2E_FOLDERS") != "0" {
		folders, err := client.ListFoldersWithResponse(ctx)
		if err != nil || folders.JSON200 == nil {
			t.Fatalf("ListFolders: %v", err)
		}
	}

	_, err = client.GetNoteWithResponse(ctx, "e2e-missing-note-id", nil)
	if !isNotFound(err) {
		t.Fatalf("GetNote of a missing note: want *APIError 404, got %v", err)
	}
}

func TestLiveNoteLifecycle(t *testing.T) {
	requireMutations(t)
	client := liveClient(t)
	ctx := context.Background()

	title := fmt.Sprintf("e2e-go-note-%d", time.Now().UnixNano())
	content := "# initial\n"
	tags := []string{"e2e"}
	created, err := client.CreateNoteFromOptions(ctx, hackmd.CreateNoteOptions{Title: &title, Content: &content, Tags: &tags})
	if err != nil {
		t.Fatal(err)
	}
	if created.JSON201 == nil {
		t.Fatalf("CreateNote: want 201, got %s", created.Status())
	}
	noteID := created.JSON201.Id
	t.Cleanup(func() {
		if _, err := client.DeleteNoteWithResponse(context.Background(), noteID); err != nil && !isNotFound(err) {
			t.Errorf("cleanup: %v", err)
		}
	})

	first, err := client.GetNoteWithResponse(ctx, noteID, nil)
	if err != nil {
		t.Fatal(err)
	}
	if first.JSON200 == nil || first.JSON200.Title != title {
		t.Fatalf("GetNote: unexpected note %+v", first.JSON200)
	}
	etag := first.HTTPResponse.Header.Get("ETag")
	if etag == "" {
		t.Fatal("GetNote: no ETag header")
	}
	again, err := client.GetNoteWithResponse(ctx, noteID, &hackmd.GetNoteParams{IfNoneMatch: &etag})
	if err != nil {
		t.Fatal(err)
	}
	if again.StatusCode() != http.StatusNotModified || again.JSON200 != nil {
		t.Fatalf("conditional GetNote: want 304 without a body, got %s", again.Status())
	}

	updated := "# updated\n"
	if _, err := client.UpdateNoteWithResponse(ctx, noteID, hackmd.UpdateNoteJSONRequestBody{
		Content:     &updated,
		Description: nullable.NewNullNullable[string](),
	}); err != nil {
		t.Fatal(err)
	}
	waitFor(t, "updated content", func() bool {
		got, err := client.GetNoteWithResponse(ctx, noteID, nil)
		return err == nil && got.JSON200 != nil && strings.Contains(got.JSON200.Content, "updated")
	})

	image, err := os.Open("../nodejs/tests/fixtures/hackmd-cute-logo.png")
	if err != nil {
		t.Fatal(err)
	}
	defer image.Close()
	uploaded, err := client.UploadNoteImageFile(ctx, noteID, title+".png", "image/png", image)
	if err != nil {
		t.Fatal(err)
	}
	if uploaded.JSON201 == nil || !strings.HasPrefix(uploaded.JSON201.Data.Link, "http") {
		t.Fatalf("UploadNoteImage: want a link, got %s", uploaded.Status())
	}

	if _, err := client.DeleteNoteWithResponse(ctx, noteID); err != nil {
		t.Fatal(err)
	}
}

func TestLiveFolderLifecycle(t *testing.T) {
	requireMutations(t)
	if os.Getenv("HACKMD_E2E_FOLDERS") == "0" {
		t.Skip("HACKMD_E2E_FOLDERS=0")
	}
	client := liveClient(t)
	ctx := context.Background()

	name := fmt.Sprintf("e2e-go-folder-%d", time.Now().UnixNano())
	created, err := client.CreateFolderWithResponse(ctx, hackmd.CreateFolderJSONRequestBody{Name: &name})
	if err != nil {
		t.Fatal(err)
	}
	if created.JSON201 == nil {
		t.Fatalf("CreateFolder: want 201, got %s", created.Status())
	}
	folderID := created.JSON201.Id
	t.Cleanup(func() {
		if _, err := client.DeleteFolderWithResponse(context.Background(), folderID); err != nil && !isNotFound(err) {
			t.Errorf("cleanup: %v", err)
		}
	})

	got, err := client.GetFolderWithResponse(ctx, folderID)
	if err != nil {
		t.Fatal(err)
	}
	if got.JSON200 == nil || got.JSON200.Name != name {
		t.Fatalf("GetFolder: unexpected folder %+v", got.JSON200)
	}

	if _, err := client.DeleteFolderWithResponse(ctx, folderID); err != nil {
		t.Fatal(err)
	}
	// Folder deletes are eventually consistent: the folder stays listed for a second or two.
	waitFor(t, "folder to disappear", func() bool {
		list, err := client.ListFoldersWithResponse(ctx)
		if err != nil || list.JSON200 == nil {
			return false
		}
		for _, f := range *list.JSON200 {
			if f.Id == folderID {
				return false
			}
		}
		return true
	})
}

func waitFor(t *testing.T, what string, done func() bool) {
	t.Helper()
	deadline := time.Now().Add(15 * time.Second)
	for !done() {
		if time.Now().After(deadline) {
			t.Fatalf("timed out waiting for %s", what)
		}
		time.Sleep(500 * time.Millisecond)
	}
}
