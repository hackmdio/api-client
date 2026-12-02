package hackmd_test

import (
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"strings"
	"sync"
	"testing"

	"github.com/oapi-codegen/nullable"

	hackmd "github.com/hackmdio/api-client/go"
)

const noteJSON = `{"id":"note-1","title":"Title","content":"Body","description":"","tags":[],
"createdAt":1,"lastChangedAt":2,"publishType":"view","shortId":"short",
"publishLink":"https://example.test/s/short","readPermission":"owner","writePermission":"owner",
"permalink":null,"teamPath":null,"userPath":"user","publishedAt":null,"lastChangeUser":null,
"tagsUpdatedAt":null,"titleUpdatedAt":null}`

type reply struct {
	status  int
	body    string
	headers map[string]string
	drop    bool // close the connection instead of answering
}

type recorded struct {
	method, path, rawPath, query string
	header                       http.Header
	body                         []byte
}

// server answers requests with queued replies and records what it received.
type server struct {
	t        *testing.T
	mu       sync.Mutex
	replies  []reply
	requests []recorded
	url      string
}

func newServer(t *testing.T) *server {
	s := &server{t: t}
	ts := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		body, _ := io.ReadAll(r.Body)
		s.mu.Lock()
		s.requests = append(s.requests, recorded{r.Method, r.URL.Path, r.URL.RawPath, r.URL.RawQuery, r.Header.Clone(), body})
		if len(s.replies) == 0 {
			s.mu.Unlock()
			t.Errorf("unexpected request %s %s", r.Method, r.URL)
			return
		}
		next := s.replies[0]
		s.replies = s.replies[1:]
		s.mu.Unlock()
		if next.drop {
			conn, _, _ := w.(http.Hijacker).Hijack()
			conn.Close()
			return
		}
		for k, v := range next.headers {
			w.Header().Set(k, v)
		}
		if next.body != "" && w.Header().Get("Content-Type") == "" {
			w.Header().Set("Content-Type", "application/json")
		}
		w.WriteHeader(next.status)
		_, _ = io.WriteString(w, next.body)
	}))
	t.Cleanup(ts.Close)
	s.url = ts.URL + "/custom/v1/"
	return s
}

func (s *server) reply(status int, body string, headers ...string) {
	h := map[string]string{}
	for i := 0; i+1 < len(headers); i += 2 {
		h[headers[i]] = headers[i+1]
	}
	s.replies = append(s.replies, reply{status: status, body: body, headers: h})
}

func (s *server) last() recorded { return s.requests[len(s.requests)-1] }

func (s *server) client(opts ...hackmd.Option) *hackmd.ClientWithResponses {
	s.t.Helper()
	opts = append([]hackmd.Option{hackmd.BaseURL(s.url), hackmd.Retries(2, 0)}, opts...)
	c, err := hackmd.New(" test-token ", opts...)
	if err != nil {
		s.t.Fatal(err)
	}
	return c
}

var ctx = context.Background()

func ptr[T any](v T) *T { return &v }

func TestAuthBaseURLAndPathEncoding(t *testing.T) {
	s := newServer(t)
	c := s.client()
	s.reply(200, noteJSON)
	if _, err := c.GetNoteWithResponse(ctx, "a/b?#", nil); err != nil {
		t.Fatal(err)
	}
	got := s.last()
	if got.header.Get("Authorization") != "Bearer test-token" {
		t.Errorf("Authorization = %q", got.header.Get("Authorization"))
	}
	if got.rawPath != "/custom/v1/notes/a%2Fb%3F%23" {
		t.Errorf("raw path = %q", got.rawPath)
	}

	s.reply(200, `[]`)
	if _, err := c.GetHistoryWithResponse(ctx, &hackmd.GetHistoryParams{Limit: ptr(7.0)}); err != nil {
		t.Fatal(err)
	}
	if s.last().query != "limit=7" {
		t.Errorf("query = %q", s.last().query)
	}
}

func TestNewValidatesArguments(t *testing.T) {
	if _, err := hackmd.New(" "); err == nil {
		t.Error("empty token accepted")
	}
	if _, err := hackmd.New("token", hackmd.Retries(-1, 0)); err == nil {
		t.Error("negative retries accepted")
	}
}

func TestTypedResponsesAndNullableFields(t *testing.T) {
	s := newServer(t)
	c := s.client()
	s.reply(200, `{"id":"u","email":null,"name":"User","userPath":"user","photo":"","upgraded":false,
"teams":[{"id":"t","ownerId":null,"name":"Docs","logo":"","path":"docs","description":null,
"visibility":"private","upgraded":false,"createdAt":1}]}`)
	me, err := c.GetMeWithResponse(ctx)
	if err != nil {
		t.Fatal(err)
	}
	if me.JSON200.Name != "User" || !me.JSON200.Teams[0].OwnerId.IsNull() {
		t.Errorf("unexpected profile %+v", me.JSON200)
	}
}

func TestCreateNote201And207(t *testing.T) {
	s := newServer(t)
	c := s.client()
	note := hackmd.CreateNoteOptions{Title: ptr("Title"), Content: ptr("Body")}
	s.reply(201, noteJSON)
	created, err := c.CreateNoteFromOptions(ctx, note)
	if err != nil || created.JSON201 == nil || created.JSON201.Id != "note-1" {
		t.Fatalf("create: %v %+v", err, created)
	}
	if got := string(s.last().body); got != `{"content":"Body","title":"Title"}` {
		t.Errorf("body = %s", got)
	}

	s.reply(207, `{"note":`+noteJSON+`,"error":"Folder unavailable"}`)
	partial, err := c.CreateNoteFromOptions(ctx, note)
	if err != nil || partial.JSON207 == nil || partial.JSON207.Note.Id != "note-1" {
		t.Fatalf("207: %v %+v", err, partial)
	}
}

func TestPatchDistinguishesOmittedAndNull(t *testing.T) {
	s := newServer(t)
	c := s.client()
	cases := []struct {
		body hackmd.UpdateNoteJSONRequestBody
		want string
	}{
		{hackmd.UpdateNoteJSONRequestBody{}, `{}`},
		{hackmd.UpdateNoteJSONRequestBody{Description: nullable.NewNullableWithValue("")}, `{"description":""}`},
		{hackmd.UpdateNoteJSONRequestBody{Description: nullable.NewNullNullable[string]()}, `{"description":null}`},
	}
	for _, tc := range cases {
		s.reply(202, "")
		if _, err := c.UpdateNoteWithResponse(ctx, "note-1", tc.body); err != nil {
			t.Fatal(err)
		}
		if got := string(s.last().body); got != tc.want {
			t.Errorf("body = %s, want %s", got, tc.want)
		}
	}
}

func TestMultipartUpload(t *testing.T) {
	s := newServer(t)
	c := s.client()
	s.reply(201, `{"data":{"link":"https://example.test/image.png"}}`)
	resp, err := c.UploadNoteImageFile(ctx, "note-1", "test.png", "image/png", strings.NewReader("\x89PNG\x00\xff"))
	if err != nil {
		t.Fatal(err)
	}
	if resp.JSON201.Data.Link != "https://example.test/image.png" {
		t.Errorf("link = %q", resp.JSON201.Data.Link)
	}
	got := s.last()
	if got.path != "/custom/v1/notes/note-1/images" ||
		!strings.HasPrefix(got.header.Get("Content-Type"), "multipart/form-data; boundary=") {
		t.Errorf("request %s %s", got.path, got.header.Get("Content-Type"))
	}
	for _, want := range []string{`name="image"; filename="test.png"`, "Content-Type: image/png", "\x89PNG\x00\xff"} {
		if !strings.Contains(string(got.body), want) {
			t.Errorf("multipart body lacks %q", want)
		}
	}
}

func TestETagConditionalGet(t *testing.T) {
	s := newServer(t)
	c := s.client()
	s.reply(200, noteJSON, "ETag", `W/"one"`)
	first, err := c.GetNoteWithResponse(ctx, "note-1", nil)
	if err != nil {
		t.Fatal(err)
	}
	etag := first.HTTPResponse.Header.Get("ETag")
	if etag != `W/"one"` || s.last().header.Get("If-None-Match") != "" {
		t.Fatalf("etag = %q", etag)
	}

	s.reply(304, "", "ETag", etag)
	cached, err := c.GetNoteWithResponse(ctx, "note-1", &hackmd.GetNoteParams{IfNoneMatch: &etag})
	if err != nil {
		t.Fatal(err)
	}
	if cached.StatusCode() != 304 || cached.JSON200 != nil {
		t.Errorf("status = %d", cached.StatusCode())
	}
	if s.last().header.Get("If-None-Match") != etag {
		t.Errorf("If-None-Match = %q", s.last().header.Get("If-None-Match"))
	}
}

func TestIdempotentRequestsRetry(t *testing.T) {
	s := newServer(t)
	c := s.client()
	for i := 0; i < 2; i++ { // the retry budget is per call
		s.replies = append(s.replies, reply{drop: true})
		s.reply(503, "")
		s.reply(200, noteJSON)
		resp, err := c.GetNoteWithResponse(ctx, "note-1", nil)
		if err != nil || resp.JSON200.Id != "note-1" {
			t.Fatalf("attempt %d: %v", i, err)
		}
	}
	if len(s.requests) != 6 {
		t.Errorf("requests = %d, want 6", len(s.requests))
	}

	s.reply(429, "")
	s.reply(200, `[]`)
	if _, err := c.ListNotesWithResponse(ctx); err != nil {
		t.Fatal(err)
	}

	s.reply(503, "")
	s.reply(204, "")
	if _, err := c.DeleteNoteWithResponse(ctx, "note-1"); err != nil {
		t.Fatal(err)
	}
	if n := len(s.requests); s.requests[n-1].method != "DELETE" || s.requests[n-2].method != "DELETE" {
		t.Error("DELETE was not retried")
	}
}

func TestPostAndPatchNeverRetry(t *testing.T) {
	calls := map[string]func(*hackmd.ClientWithResponses) error{
		"create": func(c *hackmd.ClientWithResponses) error {
			_, err := c.CreateNoteFromOptions(ctx, hackmd.CreateNoteOptions{Title: ptr("t")})
			return err
		},
		"update": func(c *hackmd.ClientWithResponses) error {
			_, err := c.UpdateNoteWithResponse(ctx, "n", hackmd.UpdateNoteJSONRequestBody{Title: ptr("t")})
			return err
		},
		"upload": func(c *hackmd.ClientWithResponses) error {
			_, err := c.UploadNoteImageFile(ctx, "n", "x.png", "image/png", strings.NewReader("x"))
			return err
		},
	}
	for name, call := range calls {
		t.Run(name, func(t *testing.T) {
			s := newServer(t)
			s.reply(503, "")
			var apiErr *hackmd.APIError
			if err := call(s.client()); !errors.As(err, &apiErr) || apiErr.StatusCode != 503 {
				t.Fatalf("err = %v", err)
			}
			if len(s.requests) != 1 {
				t.Errorf("requests = %d, want 1", len(s.requests))
			}
		})
	}
}

func TestRetryExhaustionAndRateLimit(t *testing.T) {
	s := newServer(t)
	c := s.client()
	for i := 0; i < 3; i++ {
		s.reply(503, "")
	}
	var apiErr *hackmd.APIError
	if _, err := c.ListNotesWithResponse(ctx); !errors.As(err, &apiErr) || apiErr.StatusCode != 503 {
		t.Fatalf("err = %v", err)
	}
	if len(s.requests) != 3 {
		t.Errorf("requests = %d, want 3", len(s.requests))
	}

	s.reply(429, "", "x-ratelimit-userlimit", "100", "x-ratelimit-userremaining", "0",
		"x-ratelimit-userreset", "1700000000")
	_, err := c.ListNotesWithResponse(ctx)
	if !errors.As(err, &apiErr) || apiErr.RateLimit == nil {
		t.Fatalf("err = %v", err)
	}
	if len(s.requests) != 4 { // no retry once the quota is exhausted
		t.Errorf("requests = %d, want 4", len(s.requests))
	}
	if *apiErr.RateLimit != (hackmd.RateLimit{Limit: 100, Remaining: 0, ResetAfter: 1700000000}) {
		t.Errorf("rate limit = %+v", *apiErr.RateLimit)
	}
}

func TestErrorKeepsResponseButMessageIsSafe(t *testing.T) {
	s := newServer(t)
	c := s.client()
	s.reply(404, `{"error":"private-note-body"}`)
	_, err := c.GetNoteWithResponse(ctx, "missing", nil)
	var apiErr *hackmd.APIError
	if !errors.As(err, &apiErr) || apiErr.StatusCode != 404 {
		t.Fatalf("err = %v", err)
	}
	var payload hackmd.ApiErrorResponse
	if json.Unmarshal(apiErr.Body, &payload) != nil || payload.Error != "private-note-body" {
		t.Errorf("body = %s", apiErr.Body)
	}
	if msg := err.Error(); strings.Contains(msg, "private-note-body") || strings.Contains(msg, "test-token") {
		t.Errorf("message leaks data: %s", msg)
	}
}

func TestRawErrors(t *testing.T) {
	s := newServer(t)
	c := s.client(hackmd.RawErrors(), hackmd.Retries(0, 0))
	s.reply(404, `{"error":"Note not found"}`)
	resp, err := c.GetNoteWithResponse(ctx, "missing", nil)
	if err != nil {
		t.Fatal(err)
	}
	if resp.StatusCode() != 404 || resp.JSON404 == nil || resp.JSON404.Error != "Note not found" {
		t.Errorf("unexpected response %d %+v", resp.StatusCode(), resp.JSON404)
	}
}

func TestNDJSONExportBody(t *testing.T) {
	s := newServer(t)
	c := s.client()
	s.reply(200, "{\"id\":1}\n{\"id\":2}\n", "Content-Type", "application/x-ndjson")
	resp, err := c.ExportWebhookDeliveriesWithResponse(ctx, "hook-1")
	if err != nil {
		t.Fatal(err)
	}
	if string(resp.Body) != "{\"id\":1}\n{\"id\":2}\n" {
		t.Errorf("body = %q", resp.Body)
	}
}
