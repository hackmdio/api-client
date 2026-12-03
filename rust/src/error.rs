use reqwest::{header, Response, StatusCode};
use std::{error, fmt, result};

#[derive(Debug)]
pub struct HackMDError {
    pub message: String,
}

impl fmt::Display for HackMDError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.message)
    }
}

impl error::Error for HackMDError {}

#[derive(Debug)]
pub struct HttpResponseError {
    pub message: String,
    pub code: u16,
    pub status_text: String,
    /// The response body. Kept out of `message`, which may end up in logs.
    pub body: String,
}

impl fmt::Display for HttpResponseError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{} ({})", self.message, self.code)
    }
}

impl error::Error for HttpResponseError {}

#[derive(Debug)]
pub struct MissingRequiredArgument {
    pub message: String,
}

impl fmt::Display for MissingRequiredArgument {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.message)
    }
}

impl error::Error for MissingRequiredArgument {}

#[derive(Debug)]
pub struct InternalServerError {
    pub message: String,
    pub code: u16,
    pub status_text: String,
    /// The response body. Kept out of `message`, which may end up in logs.
    pub body: String,
}

impl fmt::Display for InternalServerError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{} ({})", self.message, self.code)
    }
}

impl error::Error for InternalServerError {}

#[derive(Debug)]
pub struct TooManyRequestsError {
    pub message: String,
    pub code: u16,
    pub status_text: String,
    /// The response body. Kept out of `message`, which may end up in logs.
    pub body: String,
    /// `x-ratelimit-userlimit`, when the response has it.
    pub user_limit: Option<u32>,
    /// `x-ratelimit-userremaining`, when the response has it.
    pub user_remaining: Option<u32>,
    /// `x-ratelimit-userreset`, when the response has it.
    pub reset_after: Option<u64>,
}

impl fmt::Display for TooManyRequestsError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{} ({})", self.message, self.code)?;
        if let (Some(remaining), Some(limit)) = (self.user_remaining, self.user_limit) {
            write!(f, ": {remaining}/{limit} requests remaining")?;
        }
        Ok(())
    }
}

impl error::Error for TooManyRequestsError {}

#[derive(Debug)]
pub enum ApiError {
    HackMD(HackMDError),
    HttpResponse(HttpResponseError),
    MissingRequiredArgument(MissingRequiredArgument),
    InternalServer(InternalServerError),
    TooManyRequests(TooManyRequestsError),
    Reqwest(reqwest::Error),
    Url(url::ParseError),
    Header(header::InvalidHeaderValue),
    Serde(serde_json::Error),
}

impl fmt::Display for ApiError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            ApiError::HackMD(err) => write!(f, "HackMD error: {}", err),
            ApiError::HttpResponse(err) => write!(f, "HTTP response error: {}", err),
            ApiError::MissingRequiredArgument(err) => {
                write!(f, "Missing required argument: {}", err)
            }
            ApiError::InternalServer(err) => write!(f, "Internal server error: {}", err),
            ApiError::TooManyRequests(err) => write!(f, "Too many requests: {}", err),
            ApiError::Reqwest(err) => write!(f, "Request error: {}", err),
            ApiError::Url(err) => write!(f, "URL parse error: {}", err),
            ApiError::Header(err) => write!(f, "Header error: {}", err),
            ApiError::Serde(err) => write!(f, "Serialization error: {}", err),
        }
    }
}

impl error::Error for ApiError {}

impl From<reqwest::Error> for ApiError {
    fn from(error: reqwest::Error) -> Self {
        ApiError::Reqwest(error)
    }
}

impl From<url::ParseError> for ApiError {
    fn from(error: url::ParseError) -> Self {
        ApiError::Url(error)
    }
}

impl From<header::InvalidHeaderValue> for ApiError {
    fn from(error: header::InvalidHeaderValue) -> Self {
        ApiError::Header(error)
    }
}

impl From<serde_json::Error> for ApiError {
    fn from(error: serde_json::Error) -> Self {
        ApiError::Serde(error)
    }
}

pub type Result<T> = result::Result<T, ApiError>;

fn header_value<T: std::str::FromStr>(response: &Response, name: &str) -> Option<T> {
    response
        .headers()
        .get(name)
        .and_then(|v| v.to_str().ok())
        .and_then(|v| v.parse().ok())
}

impl ApiError {
    /// Converts a non-2xx response into an [`ApiError`].
    ///
    /// With `wrap_response_errors`, 429 becomes [`ApiError::TooManyRequests`]
    /// (with HackMD's rate-limit headers), 5xx becomes
    /// [`ApiError::InternalServer`], and anything else
    /// [`ApiError::HttpResponse`]. The response body is kept in the error's
    /// `body` field, never in its message.
    /// Without it, the plain [`reqwest::Error`] is returned.
    pub(crate) async fn from_response(response: Response, wrap_response_errors: bool) -> Self {
        let status = response.status();

        if !wrap_response_errors {
            return match response.error_for_status() {
                Err(err) => ApiError::Reqwest(err),
                Ok(_) => ApiError::HackMD(HackMDError {
                    message: format!("Unexpected response status {status}"),
                }),
            };
        }

        let status_text = status.canonical_reason().unwrap_or("Unknown").to_string();
        let user_limit = header_value(&response, "x-ratelimit-userlimit");
        let user_remaining = header_value(&response, "x-ratelimit-userremaining");
        let reset_after = header_value(&response, "x-ratelimit-userreset");
        let body = response.text().await.unwrap_or_default();
        let code = status.as_u16();

        match status {
            StatusCode::TOO_MANY_REQUESTS => ApiError::TooManyRequests(TooManyRequestsError {
                message: format!("Too many requests ({code} {status_text})"),
                code,
                status_text,
                body,
                user_limit,
                user_remaining,
                reset_after,
            }),
            _ if status.is_server_error() => ApiError::InternalServer(InternalServerError {
                message: format!("HackMD internal error ({code} {status_text})"),
                code,
                status_text,
                body,
            }),
            _ => ApiError::HttpResponse(HttpResponseError {
                message: format!("Received an error response ({code} {status_text}) from HackMD"),
                code,
                status_text,
                body,
            }),
        }
    }

    /// Converts an error from the generated client into an [`ApiError`].
    pub(crate) async fn from_raw<E>(
        error: crate::raw::Error<E>,
        wrap_response_errors: bool,
    ) -> Self {
        use crate::raw::Error;

        match error {
            Error::UnexpectedResponse(response) => {
                Self::from_response(response, wrap_response_errors).await
            }
            Error::CommunicationError(err)
            | Error::InvalidUpgrade(err)
            | Error::ResponseBodyError(err) => ApiError::Reqwest(err),
            Error::InvalidResponsePayload(_, err) => ApiError::Serde(err),
            Error::InvalidRequest(message) | Error::Custom(message) => {
                ApiError::HackMD(HackMDError { message })
            }
            // Documented error responses are stripped from the spec during
            // codegen, so this only happens if that patch is removed.
            Error::ErrorResponse(response) => {
                let status = response.status();
                ApiError::HttpResponse(HttpResponseError {
                    message: format!("Received an error response ({status}) from HackMD"),
                    code: status.as_u16(),
                    status_text: status.canonical_reason().unwrap_or("Unknown").to_string(),
                    body: String::new(),
                })
            }
        }
    }
}
