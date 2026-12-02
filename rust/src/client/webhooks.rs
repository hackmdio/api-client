use crate::{
    ApiClient, ApiWebhook, ApiWebhookDelivery, ApiWebhookLimit, ApiWebhookPage,
    CreateApiWebhookBody, CreateTeamWebhookResponse, CreateWebhookResponse, PageOptions,
    PaginatedResponseApiWebhookDelivery, Result, UpdateApiWebhookBody,
};
use futures_util::TryStreamExt;

impl ApiClient {
    fn webhook_page(
        options: &PageOptions,
    ) -> Result<(Option<ApiWebhookLimit>, Option<ApiWebhookPage>)> {
        let limit = options
            .limit
            .map(|v| Self::non_zero("limit", v))
            .transpose()?;
        let page = options
            .page
            .map(|v| Self::non_zero("page", v))
            .transpose()?;
        Ok((limit.map(ApiWebhookLimit), page.map(ApiWebhookPage)))
    }

    /// Collects an NDJSON export into a string.
    async fn send_ndjson<F, Fut>(&self, operation: F) -> Result<String>
    where
        F: Fn() -> Fut,
        Fut: std::future::Future<
            Output = std::result::Result<
                crate::raw::ResponseValue<crate::raw::ByteStream>,
                crate::raw::Error,
            >,
        >,
    {
        self.retry_request(crate::Retry::Idempotent, || async {
            match operation().await {
                Ok(stream) => {
                    let chunks: Vec<bytes::Bytes> =
                        stream.into_inner().into_inner().try_collect().await?;
                    Ok(String::from_utf8_lossy(&chunks.concat()).into_owned())
                }
                // Same as `send`: a 2xx the spec does not document is still a success.
                Err(crate::raw::Error::UnexpectedResponse(response))
                    if response.status().is_success() =>
                {
                    Ok(response.text().await?)
                }
                Err(err) => {
                    Err(crate::ApiError::from_raw(err, self.options.wrap_response_errors).await)
                }
            }
        })
        .await
    }

    /// `GET /webhooks`: the user's webhooks.
    pub async fn list_webhooks(&self) -> Result<Vec<ApiWebhook>> {
        self.send(|| self.raw.list_webhooks()).await
    }

    /// `POST /webhooks`. The response includes the signing secret, which is
    /// only returned once.
    pub async fn create_webhook(
        &self,
        payload: &CreateApiWebhookBody,
    ) -> Result<CreateWebhookResponse> {
        self.send_once(|| self.raw.create_webhook(payload)).await
    }

    /// `GET /webhooks/{hookId}`.
    pub async fn get_webhook(&self, hook_id: &str) -> Result<ApiWebhook> {
        Self::require_non_empty("hook_id", hook_id)?;
        self.send(|| self.raw.get_webhook(hook_id)).await
    }

    /// `PATCH /webhooks/{hookId}`.
    pub async fn update_webhook(
        &self,
        hook_id: &str,
        payload: &UpdateApiWebhookBody,
    ) -> Result<ApiWebhook> {
        Self::require_non_empty("hook_id", hook_id)?;
        self.send_once(|| self.raw.update_webhook(hook_id, payload))
            .await
    }

    /// `DELETE /webhooks/{hookId}`.
    pub async fn delete_webhook(&self, hook_id: &str) -> Result<()> {
        Self::require_non_empty("hook_id", hook_id)?;
        self.send(|| self.raw.delete_webhook(hook_id)).await
    }

    /// `POST /webhooks/{hookId}/ping`: send a test delivery.
    pub async fn ping_webhook(&self, hook_id: &str) -> Result<()> {
        Self::require_non_empty("hook_id", hook_id)?;
        self.send_once(|| self.raw.ping_webhook(hook_id)).await
    }

    /// `GET /webhooks/{hookId}/deliveries`.
    pub async fn list_webhook_deliveries(
        &self,
        hook_id: &str,
        options: &PageOptions,
    ) -> Result<PaginatedResponseApiWebhookDelivery> {
        Self::require_non_empty("hook_id", hook_id)?;
        let (limit, page) = Self::webhook_page(options)?;
        self.send(|| {
            self.raw
                .list_webhook_deliveries(hook_id, limit.as_ref(), page.as_ref())
        })
        .await
    }

    /// `GET /webhooks/{hookId}/deliveries/export`: all deliveries as
    /// newline-delimited JSON, returned verbatim.
    pub async fn export_webhook_deliveries(&self, hook_id: &str) -> Result<String> {
        Self::require_non_empty("hook_id", hook_id)?;
        self.send_ndjson(|| self.raw.export_webhook_deliveries(hook_id))
            .await
    }

    /// `GET /webhooks/{hookId}/deliveries/{deliveryId}`.
    pub async fn get_webhook_delivery(
        &self,
        hook_id: &str,
        delivery_id: &str,
    ) -> Result<ApiWebhookDelivery> {
        Self::require_non_empty("hook_id", hook_id)?;
        Self::require_non_empty("delivery_id", delivery_id)?;
        self.send(|| self.raw.get_webhook_delivery(hook_id, delivery_id))
            .await
    }

    /// `GET /teams/{teamPath}/webhooks`.
    pub async fn list_team_webhooks(&self, team_path: &str) -> Result<Vec<ApiWebhook>> {
        Self::require_non_empty("team_path", team_path)?;
        self.send(|| self.raw.list_team_webhooks(team_path)).await
    }

    /// `POST /teams/{teamPath}/webhooks`. See [`ApiClient::create_webhook`].
    pub async fn create_team_webhook(
        &self,
        team_path: &str,
        payload: &CreateApiWebhookBody,
    ) -> Result<CreateTeamWebhookResponse> {
        Self::require_non_empty("team_path", team_path)?;
        self.send_once(|| self.raw.create_team_webhook(team_path, payload))
            .await
    }

    /// `GET /teams/{teamPath}/webhooks/{hookId}`.
    pub async fn get_team_webhook(&self, team_path: &str, hook_id: &str) -> Result<ApiWebhook> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("hook_id", hook_id)?;
        self.send(|| self.raw.get_team_webhook(team_path, hook_id))
            .await
    }

    /// `PATCH /teams/{teamPath}/webhooks/{hookId}`.
    pub async fn update_team_webhook(
        &self,
        team_path: &str,
        hook_id: &str,
        payload: &UpdateApiWebhookBody,
    ) -> Result<ApiWebhook> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("hook_id", hook_id)?;
        self.send_once(|| self.raw.update_team_webhook(team_path, hook_id, payload))
            .await
    }

    /// `DELETE /teams/{teamPath}/webhooks/{hookId}`.
    pub async fn delete_team_webhook(&self, team_path: &str, hook_id: &str) -> Result<()> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("hook_id", hook_id)?;
        self.send(|| self.raw.delete_team_webhook(team_path, hook_id))
            .await
    }

    /// `POST /teams/{teamPath}/webhooks/{hookId}/ping`.
    pub async fn ping_team_webhook(&self, team_path: &str, hook_id: &str) -> Result<()> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("hook_id", hook_id)?;
        self.send_once(|| self.raw.ping_team_webhook(team_path, hook_id))
            .await
    }

    /// `GET /teams/{teamPath}/webhooks/{hookId}/deliveries`.
    pub async fn list_team_webhook_deliveries(
        &self,
        team_path: &str,
        hook_id: &str,
        options: &PageOptions,
    ) -> Result<PaginatedResponseApiWebhookDelivery> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("hook_id", hook_id)?;
        let (limit, page) = Self::webhook_page(options)?;
        self.send(|| {
            self.raw
                .list_team_webhook_deliveries(team_path, hook_id, limit.as_ref(), page.as_ref())
        })
        .await
    }

    /// `GET /teams/{teamPath}/webhooks/{hookId}/deliveries/export`.
    pub async fn export_team_webhook_deliveries(
        &self,
        team_path: &str,
        hook_id: &str,
    ) -> Result<String> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("hook_id", hook_id)?;
        self.send_ndjson(|| self.raw.export_team_webhook_deliveries(team_path, hook_id))
            .await
    }

    /// `GET /teams/{teamPath}/webhooks/{hookId}/deliveries/{deliveryId}`.
    pub async fn get_team_webhook_delivery(
        &self,
        team_path: &str,
        hook_id: &str,
        delivery_id: &str,
    ) -> Result<ApiWebhookDelivery> {
        Self::require_non_empty("team_path", team_path)?;
        Self::require_non_empty("hook_id", hook_id)?;
        Self::require_non_empty("delivery_id", delivery_id)?;
        self.send(|| {
            self.raw
                .get_team_webhook_delivery(team_path, hook_id, delivery_id)
        })
        .await
    }
}
