use crate::{ApiClient, ApiTrashNote, BatchRestoreTrashBody, Result, TrashBatchOperationResponse};

impl ApiClient {
    /// `GET /trash`: notes in the user's trash.
    pub async fn list_trash(&self) -> Result<Vec<ApiTrashNote>> {
        self.send(|| self.raw.list_trash()).await
    }

    /// `PUT /trash/{noteId}/restore`.
    pub async fn restore_note(&self, note_id: &str) -> Result<()> {
        Self::require_non_empty("note_id", note_id)?;
        self.send(|| self.raw.restore_note(note_id)).await
    }

    /// `PUT /trash/batch-restore`: restore several notes; per-note failures
    /// are reported in the response.
    pub async fn batch_restore(
        &self,
        payload: &BatchRestoreTrashBody,
    ) -> Result<TrashBatchOperationResponse> {
        self.send(|| self.raw.batch_restore(payload)).await
    }
}
