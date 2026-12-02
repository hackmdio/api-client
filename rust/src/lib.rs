//! A Rust client for the [HackMD API](https://hackmd.io/@docs/HackMD_API_Book).
//!
//! Request and response types, and a low-level client, are generated from
//! HackMD's OpenAPI spec (see [`raw`]). [`ApiClient`] wraps the generated
//! client with argument validation, typed errors, and retries.
//!
//! ```no_run
//! # async fn run() -> hackmd_api::Result<()> {
//! use hackmd_api::ApiClient;
//!
//! let client = ApiClient::new("<ACCESS_TOKEN>")?;
//! let me = client.get_me().await?;
//! println!("Hello, {}", me.name);
//! # Ok(())
//! # }
//! ```

mod client;
pub mod error;
#[allow(clippy::all, missing_docs, nonstandard_style, unused_imports)]
#[rustfmt::skip]
mod generated;
mod options;
mod timestamp;

/// The generated client and types, straight from HackMD's OpenAPI spec.
///
/// Use [`ApiClient::raw`] to reach operations or parameters the facade does
/// not expose. Every type in [`raw::types`] is also re-exported at the crate
/// root.
pub mod raw {
    pub use crate::generated::{types, ByteStream, Client, ClientInfo, Error, ResponseValue};
}

pub use error::{ApiError, Result};
pub use generated::types::*;
pub use options::{
    ListNoteCommentsOptions, ListVersionsOptions, PageOptions, UpdateFolderOptions,
    UpdateNoteOptions,
};
pub use timestamp::Timestamp;
pub use uuid;

/// Alias kept from 0.3 for [`ApiFolder`].
pub type Folder = ApiFolder;
/// Alias kept from 0.3 for [`ApiFolderOrder`].
pub type FolderOrder = ApiFolderOrder;
/// Alias kept from 0.3 for [`UpdateFolderOrderBody`].
pub type UpdateFolderOrderOptions = UpdateFolderOrderBody;
/// Alias kept from 0.3 for [`ApiNoteFeatures`].
pub type NoteFeatures = ApiNoteFeatures;

use crate::error::MissingRequiredArgument;
use reqwest::{header, Client as HttpClient, StatusCode, Url};
use serde::de::DeserializeOwned;
use std::{future::Future, time};

const DEFAULT_BASE_URL: &str = "https://api.hackmd.io/v1/";

/// The result of a conditional read with `If-None-Match`.
#[derive(Debug, Clone)]
pub enum Conditional<T> {
    /// `200`: the current value, and its ETag for the next conditional read.
    Modified { value: T, etag: Option<String> },
    /// `304`: the value matching the ETag is still current.
    NotModified,
}

/// Whether a request may be sent again after a transient failure.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Retry {
    /// GET, PUT, DELETE: replaying is safe.
    Idempotent,
    /// POST, PATCH: never replayed, so a write is not applied twice.
    Never,
}

#[derive(Debug, Clone)]
pub struct ApiClientOptions {
    /// Convert non-2xx responses into [`ApiError::TooManyRequests`],
    /// [`ApiError::InternalServer`] or [`ApiError::HttpResponse`]. When
    /// `false`, they surface as [`ApiError::Reqwest`].
    pub wrap_response_errors: bool,
    /// Per-request timeout.
    pub timeout: Option<time::Duration>,
    /// Retry GET, PUT and DELETE requests after rate limiting, 5xx and
    /// transport failures, with exponential backoff. POST and PATCH are never
    /// retried, and retries stop once the rate-limit quota is used up. `None`
    /// disables retries.
    pub retry_options: Option<RetryOptions>,
}

impl Default for ApiClientOptions {
    fn default() -> Self {
        Self {
            wrap_response_errors: true,
            timeout: Some(time::Duration::from_secs(30)),
            retry_options: Some(RetryOptions::default()),
        }
    }
}

#[derive(Debug, Clone)]
pub struct RetryOptions {
    /// Extra attempts after the first request.
    ///
    /// Attempt `n` (from 1) waits `base_delay * 2^n`.
    pub max_retries: u32,
    pub base_delay: time::Duration,
}

impl Default for RetryOptions {
    fn default() -> Self {
        Self {
            max_retries: 3,
            base_delay: time::Duration::from_millis(100),
        }
    }
}

/// HackMD API client.
///
/// Methods are grouped by resource: user, notes, folders, teams, trash,
/// versions, comments and webhooks.
pub struct ApiClient {
    raw: raw::Client,
    http_client: HttpClient,
    base_url: Url,
    options: ApiClientOptions,
}

impl ApiClient {
    pub fn new(access_token: &str) -> Result<Self> {
        Self::with_options(access_token, None, None)
    }

    pub fn with_base_url(access_token: &str, base_url: &str) -> Result<Self> {
        Self::with_options(access_token, Some(base_url), None)
    }

    pub fn with_options(
        access_token: &str,
        base_url: Option<&str>,
        options: Option<ApiClientOptions>,
    ) -> Result<Self> {
        if access_token.trim().is_empty() {
            return Err(Self::missing_required_argument(
                "Missing access token when creating HackMD client",
            ));
        }

        let options = options.unwrap_or_default();

        let mut headers = header::HeaderMap::new();
        headers.insert(
            header::AUTHORIZATION,
            header::HeaderValue::from_str(&format!("Bearer {access_token}"))?,
        );

        let mut client_builder = HttpClient::builder().default_headers(headers);
        if let Some(timeout) = options.timeout {
            client_builder = client_builder.timeout(timeout);
        }
        let http_client = client_builder.build()?;

        let base_url = Url::parse(&Self::normalized_base_url(
            base_url.unwrap_or(DEFAULT_BASE_URL),
        ))?;
        // The generated client appends paths such as `/notes` itself.
        let raw = raw::Client::new_with_client(
            base_url.as_str().trim_end_matches('/'),
            http_client.clone(),
        );

        Ok(Self {
            raw,
            http_client,
            base_url,
            options,
        })
    }

    /// The generated low-level client, for operations or parameters that the
    /// methods on [`ApiClient`] do not expose. It shares this client's
    /// authentication, base URL and timeout, but not its retries or error
    /// mapping.
    pub fn raw(&self) -> &raw::Client {
        &self.raw
    }

    fn missing_required_argument(message: impl Into<String>) -> ApiError {
        ApiError::MissingRequiredArgument(MissingRequiredArgument {
            message: message.into(),
        })
    }

    fn require_non_empty(value_name: &str, value: &str) -> Result<()> {
        if value.trim().is_empty() {
            return Err(Self::missing_required_argument(format!(
                "Missing {value_name} when calling HackMD API"
            )));
        }
        Ok(())
    }

    fn non_zero(value_name: &str, value: u32) -> Result<std::num::NonZeroU32> {
        std::num::NonZeroU32::new(value).ok_or_else(|| {
            Self::missing_required_argument(format!("{value_name} must be at least 1"))
        })
    }

    fn normalized_base_url(base_url: &str) -> String {
        if base_url.ends_with('/') {
            base_url.to_string()
        } else {
            format!("{base_url}/")
        }
    }

    /// Runs an idempotent (GET, PUT, DELETE) generated operation with retries
    /// and error mapping, returning the response body.
    ///
    /// A 2xx status that the spec does not document is still treated as
    /// success and its body decoded as `T`. Operations without a response body
    /// (`T = ()`) ignore whatever body such a response carries.
    async fn send<T, F, Fut>(&self, operation: F) -> Result<T>
    where
        T: DeserializeOwned,
        F: Fn() -> Fut,
        Fut: Future<Output = std::result::Result<raw::ResponseValue<T>, raw::Error>>,
    {
        self.send_with(Retry::Idempotent, operation).await
    }

    /// Like [`Self::send`], for POST and PATCH: sent once, never retried.
    async fn send_once<T, F, Fut>(&self, operation: F) -> Result<T>
    where
        T: DeserializeOwned,
        F: Fn() -> Fut,
        Fut: Future<Output = std::result::Result<raw::ResponseValue<T>, raw::Error>>,
    {
        self.send_with(Retry::Never, operation).await
    }

    /// Runs a conditional GET: a `304` becomes [`Conditional::NotModified`]
    /// instead of an error.
    async fn send_conditional<T, F, Fut>(&self, operation: F) -> Result<Conditional<T>>
    where
        F: Fn() -> Fut,
        Fut: Future<Output = std::result::Result<raw::ResponseValue<T>, raw::Error>>,
    {
        self.retry_request(Retry::Idempotent, || async {
            match operation().await {
                Ok(value) => {
                    let etag = value
                        .headers()
                        .get(header::ETAG)
                        .and_then(|v| v.to_str().ok())
                        .map(str::to_owned);
                    Ok(Conditional::Modified {
                        value: value.into_inner(),
                        etag,
                    })
                }
                Err(raw::Error::UnexpectedResponse(response))
                    if response.status() == StatusCode::NOT_MODIFIED =>
                {
                    Ok(Conditional::NotModified)
                }
                Err(err) => Err(ApiError::from_raw(err, self.options.wrap_response_errors).await),
            }
        })
        .await
    }

    async fn send_with<T, F, Fut>(&self, retry: Retry, operation: F) -> Result<T>
    where
        T: DeserializeOwned,
        F: Fn() -> Fut,
        Fut: Future<Output = std::result::Result<raw::ResponseValue<T>, raw::Error>>,
    {
        self.retry_request(retry, || async {
            match operation().await {
                Ok(value) => Ok(value.into_inner()),
                Err(raw::Error::UnexpectedResponse(response)) if response.status().is_success() => {
                    let body = response.bytes().await?;
                    serde_json::from_slice(&body).or_else(|err| {
                        // `()` only decodes from `null`.
                        serde_json::from_slice(b"null").map_err(|_| ApiError::Serde(err))
                    })
                }
                Err(err) => Err(ApiError::from_raw(err, self.options.wrap_response_errors).await),
            }
        })
        .await
    }

    async fn retry_request<F, Fut, T>(&self, retry: Retry, operation: F) -> Result<T>
    where
        F: Fn() -> Fut,
        Fut: Future<Output = Result<T>>,
    {
        let retry_options = match (&self.options.retry_options, retry) {
            (Some(config), Retry::Idempotent) => config,
            _ => return operation().await,
        };

        let mut attempt = 0;
        loop {
            match operation().await {
                Ok(result) => return Ok(result),
                Err(err)
                    if attempt < retry_options.max_retries && self.is_retryable_error(&err) =>
                {
                    attempt += 1;
                    let delay = self.exponential_backoff(attempt, retry_options.base_delay);
                    tokio::time::sleep(delay).await;
                }
                Err(err) => return Err(err),
            }
        }
    }

    fn is_retryable_error(&self, error: &ApiError) -> bool {
        match error {
            // Retrying cannot succeed once the quota is used up.
            ApiError::TooManyRequests(err) => err.user_remaining != Some(0),
            ApiError::InternalServer(_) => true,
            ApiError::Reqwest(req_err) => {
                req_err.is_timeout() || req_err.is_connect() || req_err.is_request()
            }
            _ => false,
        }
    }

    fn exponential_backoff(&self, retries: u32, base_delay: time::Duration) -> time::Duration {
        base_delay.saturating_mul(2_u32.saturating_pow(retries))
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::error::TooManyRequestsError;
    use crate::raw::ClientInfo;

    #[test]
    fn creates_client() {
        assert!(ApiClient::new("test_token").is_ok());
    }

    #[test]
    fn rejects_empty_token() {
        match ApiClient::new("   ") {
            Err(ApiError::MissingRequiredArgument(err)) => {
                assert!(err.message.contains("Missing access token"));
            }
            _ => panic!("expected MissingRequiredArgument"),
        }
    }

    #[test]
    fn normalizes_base_url() {
        let client = ApiClient::with_base_url("test_token", "https://api.example.com/v1")
            .expect("client should be created");
        assert_eq!(client.base_url.as_str(), "https://api.example.com/v1/");
        assert_eq!(client.raw.baseurl(), "https://api.example.com/v1");
    }

    #[test]
    fn accepts_options() {
        let options = ApiClientOptions {
            wrap_response_errors: false,
            timeout: Some(time::Duration::from_secs(10)),
            retry_options: None,
        };
        assert!(ApiClient::with_options("test_token", None, Some(options)).is_ok());
    }

    #[test]
    fn rate_limit_errors_are_retryable_until_the_quota_is_used_up() {
        let client = ApiClient::new("test_token").unwrap();
        let error = |user_remaining| {
            ApiError::TooManyRequests(TooManyRequestsError {
                message: "Too many requests".to_string(),
                code: 429,
                status_text: "Too Many Requests".to_string(),
                body: String::new(),
                user_limit: Some(60),
                user_remaining,
                reset_after: Some(1),
            })
        };
        assert!(client.is_retryable_error(&error(Some(5))));
        assert!(client.is_retryable_error(&error(None)));
        assert!(!client.is_retryable_error(&error(Some(0))));
    }

    #[test]
    fn exponential_backoff_doubles_between_attempts() {
        let client = ApiClient::new("test_token").unwrap();
        let base = time::Duration::from_millis(100);
        assert_eq!(client.exponential_backoff(1, base), base * 2);
        assert_eq!(client.exponential_backoff(2, base), base * 4);
        assert_eq!(client.exponential_backoff(3, base), base * 8);
    }

    #[test]
    fn update_note_options_distinguish_absent_and_null() {
        let clear = UpdateNoteOptions {
            description: Some(None),
            parent_folder_id: Some(None),
            ..Default::default()
        };
        assert_eq!(
            serde_json::to_value(&clear).unwrap(),
            serde_json::json!({ "description": null, "parentFolderId": null })
        );
        assert_eq!(
            serde_json::to_value(UpdateNoteOptions::default()).unwrap(),
            serde_json::json!({})
        );
    }

    #[test]
    fn update_folder_options_distinguish_absent_and_null() {
        let options = UpdateFolderOptions {
            name: Some("Docs".to_string()),
            description: Some(None),
            color: Some(Some("#FF6B6B".to_string())),
            ..Default::default()
        };
        assert_eq!(
            serde_json::to_value(&options).unwrap(),
            serde_json::json!({ "name": "Docs", "description": null, "color": "#FF6B6B" })
        );
    }

    #[test]
    fn note_deserializes_millisecond_timestamps() {
        let note: Note = serde_json::from_value(serde_json::json!({
            "id": "note-1",
            "title": "T",
            "description": "",
            "tags": [],
            "lastChangedAt": 1_710_000_000_000.4,
            "createdAt": 1_710_000_000_000i64,
            "titleUpdatedAt": null,
            "tagsUpdatedAt": null,
            "lastChangeUser": null,
            "publishType": "edit",
            "publishedAt": null,
            "userPath": "demo",
            "teamPath": null,
            "permalink": null,
            "shortId": "s",
            "publishLink": "https://hackmd.io/s",
            "readPermission": "owner",
            "writePermission": "owner",
            "someFutureField": true
        }))
        .unwrap();
        assert_eq!(note.created_at.timestamp_millis(), 1_710_000_000_000);
        assert_eq!(note.last_changed_at, note.created_at);
        assert!(note.folder_paths.is_empty());
    }
}
