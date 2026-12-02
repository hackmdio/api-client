use crate::{ApiClient, Note, Result, User};

impl ApiClient {
    /// `GET /me`: the authenticated user.
    pub async fn get_me(&self) -> Result<User> {
        self.send(|| self.raw.get_me()).await
    }

    /// `GET /history`: notes the user recently visited.
    pub async fn get_history(&self, limit: Option<u32>) -> Result<Vec<Note>> {
        let limit = limit.map(|v| Self::non_zero("limit", v)).transpose()?;
        let history = self.send(|| self.raw.get_history(limit)).await?;
        Ok(history.0)
    }
}
