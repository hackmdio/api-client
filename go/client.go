// Package hackmd is a client for the HackMD API (https://api.hackmd.io/v1/docs).
//
// Every API operation is a method on [ClientWithResponses], generated from the
// OpenAPI spec with oapi-codegen. [New] adds what the spec cannot express:
// authentication, retries with exponential backoff, and [*APIError] for 4xx
// and 5xx responses.
//
//	client, err := hackmd.New(os.Getenv("HACKMD_ACCESS_TOKEN"))
//	resp, err := client.GetMeWithResponse(ctx)
//	fmt.Println(resp.JSON200.Name)
package hackmd

import (
	"context"
	"errors"
	"fmt"
	"io"
	"net/http"
	"strconv"
	"strings"
	"time"
)

// DefaultBaseURL is the HackMD API endpoint used unless [BaseURL] is given.
const DefaultBaseURL = "https://api.hackmd.io/v1"

type config struct {
	baseURL    string
	httpClient HttpRequestDoer
	retries    int
	retryDelay time.Duration
	wrapErrors bool
}

// Option configures [New]. (The With* functions in this package configure the
// generated [Client] directly and are not used with [New].)
type Option func(*config)

// BaseURL sets the API endpoint, for self-hosted HackMD.
func BaseURL(url string) Option {
	return func(c *config) { c.baseURL = url }
}

// HTTPClient sets the client that sends requests. The default is an
// [http.Client] with a 30-second timeout.
func HTTPClient(doer HttpRequestDoer) Option {
	return func(c *config) { c.httpClient = doer }
}

// Retries sets how many extra attempts GET, HEAD, OPTIONS, PUT and DELETE
// requests get after a network error, 429 or 5xx (default 3), and the base
// delay; attempt n waits delay*2^n (default 100ms). POST and PATCH are never
// retried. Pass 0 to disable retries.
func Retries(retries int, delay time.Duration) Option {
	return func(c *config) { c.retries, c.retryDelay = retries, delay }
}

// RawErrors returns 4xx and 5xx responses as normal responses (with their
// JSON4xx/JSON5xx fields set) instead of [*APIError].
func RawErrors() Option {
	return func(c *config) { c.wrapErrors = false }
}

// New returns an authenticated client for the HackMD API.
func New(accessToken string, opts ...Option) (*ClientWithResponses, error) {
	token := strings.TrimSpace(accessToken)
	if token == "" {
		return nil, errors.New("hackmd: access token is required")
	}
	cfg := config{
		baseURL:    DefaultBaseURL,
		httpClient: &http.Client{Timeout: 30 * time.Second},
		retries:    3,
		retryDelay: 100 * time.Millisecond,
		wrapErrors: true,
	}
	for _, opt := range opts {
		opt(&cfg)
	}
	if cfg.retries < 0 || cfg.retryDelay < 0 {
		return nil, errors.New("hackmd: retries and retry delay must be non-negative")
	}
	return NewClientWithResponses(
		strings.TrimRight(cfg.baseURL, "/"),
		WithHTTPClient(&doer{next: cfg.httpClient, cfg: cfg}),
		WithRequestEditorFn(func(_ context.Context, req *http.Request) error {
			req.Header.Set("Authorization", "Bearer "+token)
			return nil
		}),
	)
}

// APIError is returned for 4xx and 5xx responses. Its message never includes
// the response body.
type APIError struct {
	StatusCode int
	Status     string
	Header     http.Header
	Body       []byte
	// RateLimit is set for 429 responses that carry rate-limit headers.
	RateLimit *RateLimit
}

// RateLimit holds the x-ratelimit-user* headers of a 429 response.
type RateLimit struct {
	Limit      int
	Remaining  int
	ResetAfter int
}

func (e *APIError) Error() string {
	switch {
	case e.StatusCode == http.StatusTooManyRequests:
		return "hackmd: too many requests (" + e.Status + ")"
	case e.StatusCode >= 500:
		return "hackmd: internal error (" + e.Status + ")"
	default:
		return "hackmd: received an error response (" + e.Status + ")"
	}
}

// doer adds retries and error wrapping around every generated request.
type doer struct {
	next HttpRequestDoer
	cfg  config
}

func retryable(method string) bool {
	switch method {
	case http.MethodGet, http.MethodHead, http.MethodOptions, http.MethodPut, http.MethodDelete:
		return true
	}
	return false
}

func shouldRetry(resp *http.Response) bool {
	if resp.StatusCode != http.StatusTooManyRequests && (resp.StatusCode < 500 || resp.StatusCode > 599) {
		return false
	}
	remaining, err := strconv.ParseFloat(resp.Header.Get("x-ratelimit-userremaining"), 64)
	return err != nil || remaining > 0
}

func (d *doer) Do(req *http.Request) (*http.Response, error) {
	attempts := 0
	if retryable(req.Method) {
		attempts = d.cfg.retries
	}
	var resp *http.Response
	var err error
	for attempt := 0; ; attempt++ {
		if attempt > 0 && req.GetBody != nil {
			if req.Body, err = req.GetBody(); err != nil {
				return nil, err
			}
		}
		resp, err = d.next.Do(req)
		last := attempt == attempts
		if err == nil && (last || !shouldRetry(resp)) {
			break
		}
		if err != nil && (last || req.Context().Err() != nil) {
			return nil, err
		}
		if resp != nil {
			_, _ = io.Copy(io.Discard, resp.Body)
			resp.Body.Close()
		}
		select {
		case <-time.After(d.cfg.retryDelay << (attempt + 1)):
		case <-req.Context().Done():
			return nil, req.Context().Err()
		}
	}
	if !d.cfg.wrapErrors || resp.StatusCode < 400 {
		return resp, nil
	}
	defer resp.Body.Close()
	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, fmt.Errorf("hackmd: reading %s error response: %w", resp.Status, err)
	}
	apiErr := &APIError{StatusCode: resp.StatusCode, Status: resp.Status, Header: resp.Header, Body: body}
	if resp.StatusCode == http.StatusTooManyRequests {
		limit, errL := strconv.Atoi(resp.Header.Get("x-ratelimit-userlimit"))
		remaining, errR := strconv.Atoi(resp.Header.Get("x-ratelimit-userremaining"))
		reset, _ := strconv.Atoi(resp.Header.Get("x-ratelimit-userreset"))
		if errL == nil && errR == nil {
			apiErr.RateLimit = &RateLimit{Limit: limit, Remaining: remaining, ResetAfter: reset}
		}
	}
	return nil, apiErr
}
