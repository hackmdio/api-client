use crate::{
    ApiClient, ApiFolder, ApiFolderOrder, ApiTrashNote, CreateFolderOptions, CreateNoteBody,
    CreateNoteOptions, CreateNoteResult, Note, Result, SingleNote, Team, UpdateFolderOptions,
    UpdateFolderOrderBody, UpdateNoteOptions,
};

impl ApiClient {
    /// `GET /teams`: teams the user belongs to.
    pub async fn get_teams(&self) -> Result<Vec<Team>> {
        self.send(|| self.raw.list_teams()).await
    }

    /// `GET /teams/{teamPath}/notes`.
    pub async fn get_team_notes(&self, team_path: &str) -> Result<Vec<Note>> {
        Self::require_non_empty("team_path", team_path)?;
        self.send(|| self.raw.list_team_notes(team_path)).await
    }

    /// `GET /teams/{teamPath}/notes/{noteId}`.
    pub async fn get_team_note(&self, team_path: &str, note_id: &str) -> Result<SingleNote> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("note_id", note_id)?;
        self.send(|| self.raw.get_team_note(team_path, note_id, None))
            .await
    }

    /// `GET /teams/{teamPath}/notes/{noteId}` with `If-None-Match`. See
    /// [`ApiClient::get_note_conditional`].
    pub async fn get_team_note_conditional(
        &self,
        team_path: &str,
        note_id: &str,
        etag: Option<&str>,
    ) -> Result<crate::Conditional<SingleNote>> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("note_id", note_id)?;
        self.send_conditional(|| self.raw.get_team_note(team_path, note_id, etag))
            .await
    }

    /// `POST /teams/{teamPath}/notes`. See [`ApiClient::create_note`].
    pub async fn create_team_note(
        &self,
        team_path: &str,
        payload: &CreateNoteOptions,
    ) -> Result<CreateNoteResult> {
        Self::require_non_empty("team_path", team_path)?;
        let body = CreateNoteBody::CreateNoteOptions(payload.clone());
        self.send_once(|| self.raw.create_team_note(team_path, &body))
            .await
    }

    /// `POST /teams/{teamPath}/notes` with only Markdown content.
    pub async fn create_team_note_content(
        &self,
        team_path: &str,
        content: &str,
    ) -> Result<CreateNoteResult> {
        Self::require_non_empty("team_path", team_path)?;
        let body = CreateNoteBody::String(content.to_string());
        self.send_once(|| self.raw.create_team_note(team_path, &body))
            .await
    }

    /// `PATCH /teams/{teamPath}/notes/{noteId}`.
    pub async fn update_team_note(
        &self,
        team_path: &str,
        note_id: &str,
        payload: &UpdateNoteOptions,
    ) -> Result<()> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("note_id", note_id)?;
        self.send_once(|| self.raw.update_team_note(team_path, note_id, payload))
            .await
    }

    /// `PATCH /teams/{teamPath}/notes/{noteId}` with only new content.
    pub async fn update_team_note_content(
        &self,
        team_path: &str,
        note_id: &str,
        content: &str,
    ) -> Result<()> {
        let payload = UpdateNoteOptions {
            content: Some(content.to_string()),
            ..Default::default()
        };
        self.update_team_note(team_path, note_id, &payload).await
    }

    /// `DELETE /teams/{teamPath}/notes/{noteId}`.
    pub async fn delete_team_note(&self, team_path: &str, note_id: &str) -> Result<()> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("note_id", note_id)?;
        self.send(|| self.raw.delete_team_note(team_path, note_id))
            .await
    }

    /// `GET /teams/{teamPath}/folders`.
    pub async fn get_team_folders(&self, team_path: &str) -> Result<Vec<ApiFolder>> {
        Self::require_non_empty("team_path", team_path)?;
        self.send(|| self.raw.list_team_folders(team_path)).await
    }

    /// `POST /teams/{teamPath}/folders`.
    pub async fn create_team_folder(
        &self,
        team_path: &str,
        payload: &CreateFolderOptions,
    ) -> Result<ApiFolder> {
        Self::require_non_empty("team_path", team_path)?;
        self.send_once(|| self.raw.create_team_folder(team_path, payload))
            .await
    }

    /// `GET /teams/{teamPath}/folders/{folderId}`.
    pub async fn get_team_folder(&self, team_path: &str, folder_id: &str) -> Result<ApiFolder> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("folder_id", folder_id)?;
        self.send(|| self.raw.get_team_folder(team_path, folder_id))
            .await
    }

    /// `PATCH /teams/{teamPath}/folders/{folderId}`.
    pub async fn update_team_folder(
        &self,
        team_path: &str,
        folder_id: &str,
        payload: &UpdateFolderOptions,
    ) -> Result<()> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("folder_id", folder_id)?;
        self.send_once(|| self.raw.update_team_folder(team_path, folder_id, payload))
            .await
    }

    /// `DELETE /teams/{teamPath}/folders/{folderId}`.
    pub async fn delete_team_folder(&self, team_path: &str, folder_id: &str) -> Result<()> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("folder_id", folder_id)?;
        self.send(|| self.raw.delete_team_folder(team_path, folder_id))
            .await
    }

    /// `GET /teams/{teamPath}/folders/folder-order`.
    pub async fn get_team_folder_order(&self, team_path: &str) -> Result<ApiFolderOrder> {
        Self::require_non_empty("team_path", team_path)?;
        self.send(|| self.raw.get_team_folder_order(team_path))
            .await
    }

    /// `PUT /teams/{teamPath}/folders/folder-order`.
    pub async fn update_team_folder_order(
        &self,
        team_path: &str,
        payload: &UpdateFolderOrderBody,
    ) -> Result<()> {
        Self::require_non_empty("team_path", team_path)?;
        self.send(|| self.raw.update_team_folder_order(team_path, payload))
            .await
    }

    /// `GET /teams/{teamPath}/trash`.
    pub async fn list_team_trash(&self, team_path: &str) -> Result<Vec<ApiTrashNote>> {
        Self::require_non_empty("team_path", team_path)?;
        self.send(|| self.raw.list_team_trash(team_path)).await
    }
}
