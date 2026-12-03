"""Errors raised for non-2xx responses (see docs/conformance.md)."""

from __future__ import annotations

import httpx2


class HackMDError(Exception):
    """Base class for every error raised by this package."""


class HttpResponseError(HackMDError):
    """The API returned a 4xx or 5xx response.

    The message never includes the response body or the access token. The
    original request and response stay available on the error.
    """

    def __init__(self, response: httpx2.Response) -> None:
        self.response = response
        self.request = response.request
        self.code = response.status_code
        self.status_text = response.reason_phrase
        super().__init__(f"{self._prefix()} ({self.code} {self.status_text})")

    def _prefix(self) -> str:
        return "Received an error response from HackMD"


class InternalServerError(HttpResponseError):
    """The API returned a 5xx response."""

    def _prefix(self) -> str:
        return "HackMD internal error"


class TooManyRequestsError(HttpResponseError):
    """The API returned 429. Rate-limit headers are parsed when present."""

    def __init__(self, response: httpx2.Response) -> None:
        super().__init__(response)
        self.user_limit = _int_header(response, "x-ratelimit-userlimit")
        self.user_remaining = _int_header(response, "x-ratelimit-userremaining")
        self.reset_after = _int_header(response, "x-ratelimit-userreset")

    def _prefix(self) -> str:
        return "Too many requests"


def _int_header(response: httpx2.Response, name: str) -> int | None:
    try:
        return int(response.headers[name])
    except (KeyError, ValueError):
        return None


def error_for(response: httpx2.Response) -> HttpResponseError:
    if response.status_code == 429:
        return TooManyRequestsError(response)
    if response.status_code >= 500:
        return InternalServerError(response)
    return HttpResponseError(response)


__all__ = [
    "HackMDError",
    "HttpResponseError",
    "InternalServerError",
    "TooManyRequestsError",
]
