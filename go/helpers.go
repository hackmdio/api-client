package hackmd

import (
	"bytes"
	"context"
	"encoding/json"
	"io"
	"mime/multipart"
	"net/textproto"
)

// CreateNoteFromOptions creates a note from its properties.
//
// The spec's create-note body is a union (properties or raw content), and the
// generated CreateNoteJSONRequestBody does not serialize it, so use this
// instead of CreateNoteWithResponse.
func (c *ClientWithResponses) CreateNoteFromOptions(
	ctx context.Context, note CreateNoteOptions, reqEditors ...RequestEditorFn,
) (*CreateNoteResponse, error) {
	body, err := json.Marshal(note)
	if err != nil {
		return nil, err
	}
	return c.CreateNoteWithBodyWithResponse(ctx, "application/json", bytes.NewReader(body), reqEditors...)
}

// CreateTeamNoteFromOptions creates a note in a team workspace; see
// [ClientWithResponses.CreateNoteFromOptions].
func (c *ClientWithResponses) CreateTeamNoteFromOptions(
	ctx context.Context, teamPath string, note CreateTeamNoteOptions, reqEditors ...RequestEditorFn,
) (*CreateTeamNoteResponse, error) {
	body, err := json.Marshal(note)
	if err != nil {
		return nil, err
	}
	return c.CreateTeamNoteWithBodyWithResponse(ctx, teamPath, "application/json", bytes.NewReader(body), reqEditors...)
}

// UploadNoteImageFile uploads an image to a note as multipart/form-data.
// contentType is the image's MIME type, such as "image/png".
func (c *ClientWithResponses) UploadNoteImageFile(
	ctx context.Context, noteID, fileName, contentType string, image io.Reader,
	reqEditors ...RequestEditorFn,
) (*UploadNoteImageResponse, error) {
	var buf bytes.Buffer
	form := multipart.NewWriter(&buf)
	header := make(textproto.MIMEHeader)
	header.Set("Content-Disposition", `form-data; name="image"; filename="`+escapeQuotes(fileName)+`"`)
	header.Set("Content-Type", contentType)
	part, err := form.CreatePart(header)
	if err != nil {
		return nil, err
	}
	if _, err := io.Copy(part, image); err != nil {
		return nil, err
	}
	if err := form.Close(); err != nil {
		return nil, err
	}
	return c.UploadNoteImageWithBodyWithResponse(ctx, noteID, form.FormDataContentType(), &buf, reqEditors...)
}

func escapeQuotes(s string) string {
	var b bytes.Buffer
	for _, r := range s {
		if r == '"' || r == '\\' {
			b.WriteByte('\\')
		}
		b.WriteRune(r)
	}
	return b.String()
}
