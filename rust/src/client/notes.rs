use crate::{
    ApiClient, ApiError, Conditional, CreateNoteBody, CreateNoteOptions, CreateNoteResult, Note,
    NoteImageUploadResponse, Result, SingleNote, UpdateNoteOptions,
};

impl ApiClient {
    /// `GET /notes`: the user's notes.
    pub async fn get_note_list(&self) -> Result<Vec<Note>> {
        self.send(|| self.raw.list_notes()).await
    }

    /// `GET /notes/{noteId}`: a note with its content.
    pub async fn get_note(&self, note_id: &str) -> Result<SingleNote> {
        Self::require_non_empty("note_id", note_id)?;
        self.send(|| self.raw.get_note(note_id, None)).await
    }

    /// `GET /notes/{noteId}` with `If-None-Match`: a note, unless it still
    /// matches `etag`.
    ///
    /// Pass the ETag from the previous [`Conditional::Modified`], or `None`
    /// for the first read.
    pub async fn get_note_conditional(
        &self,
        note_id: &str,
        etag: Option<&str>,
    ) -> Result<Conditional<SingleNote>> {
        Self::require_non_empty("note_id", note_id)?;
        self.send_conditional(|| self.raw.get_note(note_id, etag))
            .await
    }

    /// `POST /notes`: create a note.
    ///
    /// HackMD may answer `207 Multi-Status` when the note was created but some
    /// options (for example the permalink) could not be applied; see
    /// [`CreateNoteResult::partial_error`].
    pub async fn create_note(&self, payload: &CreateNoteOptions) -> Result<CreateNoteResult> {
        let body = CreateNoteBody::CreateNoteOptions(payload.clone());
        self.send_once(|| self.raw.create_note(&body)).await
    }

    /// `POST /notes` with only Markdown content.
    pub async fn create_note_content(&self, content: &str) -> Result<CreateNoteResult> {
        let body = CreateNoteBody::String(content.to_string());
        self.send_once(|| self.raw.create_note(&body)).await
    }

    /// `PATCH /notes/{noteId}`: update a note's content or metadata.
    pub async fn update_note(&self, note_id: &str, payload: &UpdateNoteOptions) -> Result<()> {
        Self::require_non_empty("note_id", note_id)?;
        self.send_once(|| self.raw.update_note(note_id, payload))
            .await
    }

    /// `PATCH /notes/{noteId}` with only new content.
    pub async fn update_note_content(&self, note_id: &str, content: &str) -> Result<()> {
        let payload = UpdateNoteOptions {
            content: Some(content.to_string()),
            ..Default::default()
        };
        self.update_note(note_id, &payload).await
    }

    /// `DELETE /notes/{noteId}`: move a note to the trash.
    pub async fn delete_note(&self, note_id: &str) -> Result<()> {
        Self::require_non_empty("note_id", note_id)?;
        self.send(|| self.raw.delete_note(note_id)).await
    }

    /// `POST /notes/{noteId}/images`: upload an image for use in a note.
    ///
    /// Implemented by hand: the generator does not support multipart bodies.
    pub async fn upload_note_image(
        &self,
        note_id: &str,
        image_bytes: bytes::Bytes,
        file_name: &str,
        mime_type: &str,
    ) -> Result<NoteImageUploadResponse> {
        Self::require_non_empty("note_id", note_id)?;
        let mut url = self.base_url.clone();
        url.path_segments_mut()
            .map_err(|_| url::ParseError::RelativeUrlWithoutBase)?
            .pop_if_empty()
            .extend(["notes", note_id, "images"]);

        self.retry_request(crate::Retry::Never, || async {
            let part = reqwest::multipart::Part::stream(image_bytes.clone())
                .file_name(file_name.to_string())
                .mime_str(mime_type)?;
            let form = reqwest::multipart::Form::new().part("image", part);
            let response = self
                .http_client
                .post(url.clone())
                .multipart(form)
                .send()
                .await?;
            if response.status().is_success() {
                Ok(response.json().await?)
            } else {
                Err(ApiError::from_response(response, self.options.wrap_response_errors).await)
            }
        })
        .await
    }
}

impl CreateNoteResult {
    /// The created note.
    pub fn note(&self) -> &SingleNote {
        match self {
            Self::SingleNote(note) => note,
            Self::CreateNoteMultiStatusResponse(partial) => &partial.note,
        }
    }

    /// The created note, by value.
    pub fn into_note(self) -> SingleNote {
        match self {
            Self::SingleNote(note) => note,
            Self::CreateNoteMultiStatusResponse(partial) => partial.note,
        }
    }

    /// Why part of the request was not applied, for a `207 Multi-Status`
    /// response.
    pub fn partial_error(&self) -> Option<&str> {
        match self {
            Self::SingleNote(_) => None,
            Self::CreateNoteMultiStatusResponse(partial) => Some(&partial.error),
        }
    }
}
