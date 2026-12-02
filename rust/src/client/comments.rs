use crate::{
    ApiClient, ApiCommentDetail, ApiCommentId, ApiCommentLimit, ApiCommentPage,
    ApiCommentResolutionResponse, ApiCommentThreadId, GetNoteComments, ListNoteCommentsOptions,
    Result,
};
use uuid::Uuid;

impl ApiClient {
    /// `GET /notes/{noteId}/comments`.
    pub async fn list_note_comments(
        &self,
        note_id: &str,
        options: &ListNoteCommentsOptions,
    ) -> Result<GetNoteComments> {
        Self::require_non_empty("note_id", note_id)?;
        let limit = options
            .limit
            .map(|v| Self::non_zero("limit", v))
            .transpose()?;
        let limit = limit.map(ApiCommentLimit);
        let page = options
            .page
            .map(|v| Self::non_zero("page", v))
            .transpose()?;
        let page = page.map(ApiCommentPage);
        let thread_id = options.thread_id.map(ApiCommentThreadId);
        self.send(|| {
            self.raw.list_note_comments(
                note_id,
                options.comment_status,
                options.is_thread_head,
                limit.as_ref(),
                page.as_ref(),
                options.sort,
                thread_id.as_ref(),
                options.thread_status,
            )
        })
        .await
    }

    /// `GET /notes/{noteId}/comments/{commentId}`: one comment or reply.
    pub async fn get_note_comment(
        &self,
        note_id: &str,
        comment_id: Uuid,
    ) -> Result<ApiCommentDetail> {
        Self::require_non_empty("note_id", note_id)?;
        let comment_id = ApiCommentId(comment_id);
        self.send(|| self.raw.get_note_comment(note_id, &comment_id))
            .await
    }

    /// `PUT /notes/{noteId}/comments/{commentId}/resolution`.
    pub async fn resolve_note_comment(
        &self,
        note_id: &str,
        comment_id: Uuid,
    ) -> Result<ApiCommentResolutionResponse> {
        Self::require_non_empty("note_id", note_id)?;
        let comment_id = ApiCommentId(comment_id);
        self.send(|| self.raw.resolve_note_comment(note_id, &comment_id))
            .await
    }

    /// `DELETE /notes/{noteId}/comments/{commentId}/resolution`.
    pub async fn unresolve_note_comment(
        &self,
        note_id: &str,
        comment_id: Uuid,
    ) -> Result<ApiCommentResolutionResponse> {
        Self::require_non_empty("note_id", note_id)?;
        let comment_id = ApiCommentId(comment_id);
        self.send(|| self.raw.unresolve_note_comment(note_id, &comment_id))
            .await
    }
}
