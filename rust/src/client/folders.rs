use crate::{
    ApiClient, ApiFolder, ApiFolderOrder, CreateFolderOptions, Result, UpdateFolderOptions,
    UpdateFolderOrderBody,
};

impl ApiClient {
    /// `GET /folders`: the user's folders.
    pub async fn get_folders(&self) -> Result<Vec<ApiFolder>> {
        self.send(|| self.raw.list_folders()).await
    }

    /// `POST /folders`: create a folder.
    pub async fn create_folder(&self, payload: &CreateFolderOptions) -> Result<ApiFolder> {
        self.send_once(|| self.raw.create_folder(payload)).await
    }

    /// `GET /folders/{folderId}`.
    pub async fn get_folder(&self, folder_id: &str) -> Result<ApiFolder> {
        Self::require_non_empty("folder_id", folder_id)?;
        self.send(|| self.raw.get_folder(folder_id)).await
    }

    /// `PATCH /folders/{folderId}`.
    pub async fn update_folder(
        &self,
        folder_id: &str,
        payload: &UpdateFolderOptions,
    ) -> Result<()> {
        Self::require_non_empty("folder_id", folder_id)?;
        self.send_once(|| self.raw.update_folder(folder_id, payload))
            .await
    }

    /// `DELETE /folders/{folderId}`.
    pub async fn delete_folder(&self, folder_id: &str) -> Result<()> {
        Self::require_non_empty("folder_id", folder_id)?;
        self.send(|| self.raw.delete_folder(folder_id)).await
    }

    /// `GET /folders/folder-order`: display order of folders per parent.
    pub async fn get_folder_order(&self) -> Result<ApiFolderOrder> {
        self.send(|| self.raw.get_folder_order()).await
    }

    /// `PUT /folders/folder-order`.
    pub async fn update_folder_order(&self, payload: &UpdateFolderOrderBody) -> Result<()> {
        self.send(|| self.raw.update_folder_order(payload)).await
    }
}
