"""Retry and error handling at the HTTP layer, so every generated operation gets it."""

from __future__ import annotations

import asyncio
import time

import httpx2

from .errors import error_for

RETRYABLE_METHODS = frozenset({"GET", "HEAD", "OPTIONS", "PUT", "DELETE"})


def _should_retry(response: httpx2.Response) -> bool:
    if response.status_code != 429 and not 500 <= response.status_code < 600:
        return False
    remaining = response.headers.get("x-ratelimit-userremaining")
    try:
        return remaining is None or float(remaining) > 0
    except ValueError:
        return True


class RetryTransport(httpx2.BaseTransport):
    """Retries idempotent requests on network errors, 429 and 5xx with backoff."""

    def __init__(self, inner: httpx2.BaseTransport, retries: int, base_delay: float) -> None:
        self._inner = inner
        self._retries = retries
        self._base_delay = base_delay

    def handle_request(self, request: httpx2.Request) -> httpx2.Response:
        attempts = self._retries if request.method in RETRYABLE_METHODS else 0
        for attempt in range(attempts + 1):
            last = attempt == attempts
            try:
                response = self._inner.handle_request(request)
            except httpx2.TransportError:
                if last:
                    raise
            else:
                if last or not _should_retry(response):
                    return response
                response.close()
            time.sleep(self._base_delay * 2 ** (attempt + 1))
        raise AssertionError("unreachable")

    def close(self) -> None:
        self._inner.close()


class AsyncRetryTransport(httpx2.AsyncBaseTransport):
    """Async variant of `RetryTransport`."""

    def __init__(self, inner: httpx2.AsyncBaseTransport, retries: int, base_delay: float) -> None:
        self._inner = inner
        self._retries = retries
        self._base_delay = base_delay

    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        attempts = self._retries if request.method in RETRYABLE_METHODS else 0
        for attempt in range(attempts + 1):
            last = attempt == attempts
            try:
                response = await self._inner.handle_async_request(request)
            except httpx2.TransportError:
                if last:
                    raise
            else:
                if last or not _should_retry(response):
                    return response
                await response.aclose()
            await asyncio.sleep(self._base_delay * 2 ** (attempt + 1))
        raise AssertionError("unreachable")

    async def aclose(self) -> None:
        await self._inner.aclose()


def raise_for_error(response: httpx2.Response) -> None:
    """Response hook: turn 4xx/5xx into `HttpResponseError` subclasses."""
    if response.status_code >= 400:
        response.read()
        raise error_for(response)


async def araise_for_error(response: httpx2.Response) -> None:
    if response.status_code >= 400:
        await response.aread()
        raise error_for(response)
