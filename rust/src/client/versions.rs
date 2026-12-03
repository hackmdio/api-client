use crate::{
    ApiClient, CompareNoteVersions, CreateNoteVersionBody, GetNoteVersions, ListVersionsOptions,
    NoteVersion, NoteVersionMetadata, Result, UpdateNoteVersionBody,
};

impl ApiClient {
    /// `GET /notes/{noteId}/versions`.
    pub async fn list_versions(
        &self,
        note_id: &str,
        options: &ListVersionsOptions,
    ) -> Result<GetNoteVersions> {
        Self::require_non_empty("note_id", note_id)?;
        let limit = options
            .limit
            .map(|v| Self::non_zero("limit", v))
            .transpose()?;
        let page = options
            .page
            .map(|v| Self::non_zero("page", v))
            .transpose()?;
        self.send(|| {
            self.raw.list_versions(
                note_id,
                options.created_after.as_deref(),
                options.created_before.as_deref(),
                options.created_by.as_deref(),
                limit,
                options.named_only,
                page,
                options.q.as_deref(),
            )
        })
        .await
    }

    /// `POST /notes/{noteId}/versions`: create a named version from live
    /// content or an existing saved version.
    pub async fn create_version(
        &self,
        note_id: &str,
        payload: &CreateNoteVersionBody,
    ) -> Result<NoteVersionMetadata> {
        Self::require_non_empty("note_id", note_id)?;
        self.send_once(|| self.raw.create_version(note_id, payload))
            .await
    }

    /// `PATCH /notes/{noteId}/versions`: update a named version's metadata.
    pub async fn update_version(
        &self,
        note_id: &str,
        payload: &UpdateNoteVersionBody,
    ) -> Result<NoteVersionMetadata> {
        Self::require_non_empty("note_id", note_id)?;
        self.send_once(|| self.raw.update_version(note_id, payload))
            .await
    }

    /// `GET /notes/{noteId}/versions/compare`.
    ///
    /// `base` and `target` are `note_content` or `version:{id}`.
    pub async fn compare_versions(
        &self,
        note_id: &str,
        base: &str,
        target: &str,
    ) -> Result<CompareNoteVersions> {
        Self::require_non_empty("note_id", note_id)?;
        Self::require_non_empty("base", base)?;
        Self::require_non_empty("target", target)?;
        self.send(|| self.raw.compare_versions(note_id, base, target))
            .await
    }

    /// `GET /notes/{noteId}/versions/{versionId}`.
    pub async fn get_version(&self, note_id: &str, version_id: &str) -> Result<NoteVersion> {
        Self::require_non_empty("note_id", note_id)?;
        Self::require_non_empty("version_id", version_id)?;
        self.send(|| self.raw.get_version(note_id, version_id))
            .await
    }
}
