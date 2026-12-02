"""HackMD API client for Python.

`API` (sync) and `AsyncAPI` (async) expose one method per API operation,
generated from the OpenAPI spec. Request and response models live in
`hackmd_api.models`; every raw operation is under `hackmd_api.generated.api`.
"""

from __future__ import annotations

from types import TracebackType
from typing import Any

import httpx2

from . import generated
from ._operations import AsyncOperations, Operations
from ._transport import AsyncRetryTransport, RetryTransport, araise_for_error, raise_for_error
from .errors import HackMDError, HttpResponseError, InternalServerError, TooManyRequestsError
from .generated import models
from .generated.client import AuthenticatedClient
from .generated.types import UNSET, File, Unset

DEFAULT_BASE_URL = "https://api.hackmd.io/v1"


def _client(
    access_token: str,
    base_url: str,
    *,
    timeout: float,
    retries: int,
    retry_delay: float,
    wrap_response_errors: bool,
    transport: Any,
    asynchronous: bool,
) -> AuthenticatedClient:
    token = access_token.strip() if isinstance(access_token, str) else ""
    if not token:
        raise ValueError("access_token is required")
    if isinstance(retries, bool) or not isinstance(retries, int) or retries < 0:
        raise ValueError("retries must be a non-negative integer")
    if retry_delay < 0:
        raise ValueError("retry_delay must be non-negative")

    base_url = base_url.rstrip("/")
    client = AuthenticatedClient(base_url=base_url, token=token)
    options: dict[str, Any] = {
        "base_url": base_url,
        "headers": {"Authorization": f"Bearer {token}"},
        "timeout": timeout,
    }
    if asynchronous:
        async_inner = transport or httpx2.AsyncHTTPTransport()
        client.set_async_httpx_client(
            httpx2.AsyncClient(
                transport=AsyncRetryTransport(async_inner, retries, retry_delay),
                event_hooks={"response": [araise_for_error] if wrap_response_errors else []},
                **options,
            )
        )
    else:
        inner = transport or httpx2.HTTPTransport()
        client.set_httpx_client(
            httpx2.Client(
                transport=RetryTransport(inner, retries, retry_delay),
                event_hooks={"response": [raise_for_error] if wrap_response_errors else []},
                **options,
            )
        )
    return client


class API(Operations):
    """Synchronous HackMD API client. Use it as a context manager to close connections.

    Args:
        access_token: A HackMD API token. This class never reads environment variables.
        base_url: API base URL, for self-hosted HackMD.
        timeout: Seconds before a request times out.
        retries: Extra attempts for GET/HEAD/OPTIONS/PUT/DELETE after a network
            error, 429 or 5xx. POST and PATCH are never retried. 0 disables retries.
        retry_delay: Base delay in seconds; attempt n waits `retry_delay * 2**n`.
        wrap_response_errors: Raise `HttpResponseError` subclasses for 4xx/5xx. When
            False, methods return the generated error model (or None) instead.
        transport: Inner `httpx2.BaseTransport`, e.g. `httpx2.MockTransport` in tests.
    """

    def __init__(
        self,
        access_token: str,
        base_url: str = DEFAULT_BASE_URL,
        *,
        timeout: float = 30,
        retries: int = 3,
        retry_delay: float = 0.1,
        wrap_response_errors: bool = True,
        transport: httpx2.BaseTransport | None = None,
    ) -> None:
        self._client = _client(
            access_token,
            base_url,
            timeout=timeout,
            retries=retries,
            retry_delay=retry_delay,
            wrap_response_errors=wrap_response_errors,
            transport=transport,
            asynchronous=False,
        )

    @property
    def client(self) -> AuthenticatedClient:
        """The generated client, for `sync_detailed` calls that need status and headers."""
        return self._client

    def close(self) -> None:
        self._client.get_httpx_client().close()

    def __enter__(self) -> API:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()


class AsyncAPI(AsyncOperations):
    """Asynchronous HackMD API client. Use it with `async with`. Options match `API`."""

    def __init__(
        self,
        access_token: str,
        base_url: str = DEFAULT_BASE_URL,
        *,
        timeout: float = 30,
        retries: int = 3,
        retry_delay: float = 0.1,
        wrap_response_errors: bool = True,
        transport: httpx2.AsyncBaseTransport | None = None,
    ) -> None:
        self._client = _client(
            access_token,
            base_url,
            timeout=timeout,
            retries=retries,
            retry_delay=retry_delay,
            wrap_response_errors=wrap_response_errors,
            transport=transport,
            asynchronous=True,
        )

    @property
    def client(self) -> AuthenticatedClient:
        """The generated client, for `asyncio_detailed` calls that need status and headers."""
        return self._client

    async def aclose(self) -> None:
        await self._client.get_async_httpx_client().aclose()

    async def __aenter__(self) -> AsyncAPI:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        await self.aclose()


__all__ = [
    "API",
    "AsyncAPI",
    "DEFAULT_BASE_URL",
    "File",
    "HackMDError",
    "HttpResponseError",
    "InternalServerError",
    "TooManyRequestsError",
    "UNSET",
    "Unset",
    "generated",
    "models",
]
