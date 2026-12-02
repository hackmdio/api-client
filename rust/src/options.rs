//! Handwritten request types.
//!
//! Most request and response types are generated from the HackMD OpenAPI spec
//! (see [`crate::raw::types`]). The types here replace generated ones where
//! the generator cannot express the API's semantics, or add ergonomic query
//! option structs for operations with many optional parameters.
//!
//! `UpdateNoteOptions` and `UpdateFolderOptions` have fields that are both
//! optional and nullable: leaving a field `None` keeps the current value,
//! `Some(None)` sends `null` to clear it, and `Some(Some(value))` sets it. The
//! generated code would collapse the first two cases. `xtask` fails codegen if
//! the spec changes the properties of these types, so they cannot drift.

use crate::raw::types::{ApiCommentStatus, ListNoteCommentsSort, NotePermissionRole};
use serde::{Deserialize, Serialize};

/// Body for `PATCH /notes/{noteId}` and `PATCH /teams/{teamPath}/notes/{noteId}`.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize, Default)]
#[serde(rename_all = "camelCase")]
pub struct UpdateNoteOptions {
    #[serde(skip_serializing_if = "Option::is_none")]
    pub title: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub content: Option<String>,
    /// `Some(None)` removes the description metadata.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub description: Option<Option<String>>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub tags: Option<Vec<String>>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub read_permission: Option<NotePermissionRole>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub write_permission: Option<NotePermissionRole>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub permalink: Option<String>,
    /// `Some(None)` moves the note out of its folder.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub parent_folder_id: Option<Option<String>>,
}

/// Body for `PATCH /folders/{folderId}` and
/// `PATCH /teams/{teamPath}/folders/{folderId}`.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize, Default)]
#[serde(rename_all = "camelCase")]
pub struct UpdateFolderOptions {
    #[serde(skip_serializing_if = "Option::is_none")]
    pub name: Option<String>,
    /// `Some(None)` moves the folder to the root.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub parent_folder_id: Option<Option<String>>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub description: Option<Option<String>>,
    /// Emoji unified codepoint, such as `1F525`.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub icon: Option<Option<String>>,
    /// Hex color such as `#FF6B6B`.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub color: Option<Option<String>>,
}

/// Query options for [`crate::ApiClient::list_versions`].
#[derive(Debug, Clone, PartialEq, Eq, Default)]
pub struct ListVersionsOptions {
    /// Versions created at or after this ISO-8601 datetime.
    pub created_after: Option<String>,
    /// Versions created at or before this ISO-8601 datetime.
    pub created_before: Option<String>,
    pub created_by: Option<String>,
    /// Defaults to 50 on the server.
    pub limit: Option<u32>,
    pub named_only: Option<bool>,
    /// Starts at 1.
    pub page: Option<u32>,
    pub q: Option<String>,
}

/// Query options for [`crate::ApiClient::list_note_comments`].
#[derive(Debug, Clone, PartialEq, Eq, Default)]
pub struct ListNoteCommentsOptions {
    pub comment_status: Option<ApiCommentStatus>,
    /// `Some(true)` lists thread heads only. The API accepts no other value.
    pub is_thread_head: Option<bool>,
    /// 1..=100, defaults to 50 on the server.
    pub limit: Option<u32>,
    /// Starts at 1.
    pub page: Option<u32>,
    pub sort: Option<ListNoteCommentsSort>,
    pub thread_id: Option<uuid::Uuid>,
    pub thread_status: Option<ApiCommentStatus>,
}

/// Pagination for webhook delivery listings.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Default)]
pub struct PageOptions {
    /// 1..=100, defaults to 20 on the server.
    pub limit: Option<u32>,
    /// Starts at 1.
    pub page: Option<u32>,
}
