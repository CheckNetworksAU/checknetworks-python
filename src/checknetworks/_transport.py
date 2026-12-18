"""The httpx2 transports every call goes through. Hand-written.

For each request, in this order:

1. a write (POST, PUT, PATCH, DELETE) without an ``Idempotency-Key`` gets one,
   a random UUID, so every retry below reuses it and never does the work twice;
2. the current access token is sent, fetched afresh when it is due;
3. a 401 drops the token and sends the request once more with a new one;
4. a 429, 503 or 409 with a ``Retry-After`` is waited out and sent again, up
   to ``max_retries`` times, unless it asks for more than ``max_retry_wait``
   seconds: then the response comes back to you.
"""

from __future__ import annotations

import asyncio
import email.utils
import time
import uuid
from collections.abc import Callable

import httpx2

from ._auth import TokenProvider

WRITES = frozenset({"POST", "PUT", "PATCH", "DELETE"})
RETRY_STATUSES = frozenset({409, 429, 503})


def retry_after_seconds(response: httpx2.Response) -> float | None:
    """``Retry-After`` in seconds, as a number or an HTTP date; None when absent or unreadable."""
    value = response.headers.get("Retry-After", "").strip()
    if not value:
        return None
    if value.isdigit():
        return float(value)
    try:
        at = email.utils.parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    return max(0.0, at.timestamp() - time.time())


def _add_idempotency_key(request: httpx2.Request) -> None:
    if request.method.upper() in WRITES and "Idempotency-Key" not in request.headers:
        request.headers["Idempotency-Key"] = str(uuid.uuid4())


class _Policy:
    def __init__(self, max_retries: int, max_retry_wait: float) -> None:
        self.max_retries = max_retries
        self.max_retry_wait = max_retry_wait

    def wait(self, response: httpx2.Response, attempt: int) -> float | None:
        if attempt >= self.max_retries or response.status_code not in RETRY_STATUSES:
            return None
        wait = retry_after_seconds(response)
        if wait is None or wait > self.max_retry_wait:
            return None
        return wait


class Transport(httpx2.BaseTransport):
    def __init__(
        self,
        tokens: TokenProvider,
        *,
        max_retries: int = 2,
        max_retry_wait: float = 60,
        inner: httpx2.BaseTransport | None = None,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self._tokens = tokens
        self._policy = _Policy(max_retries, max_retry_wait)
        self._inner = inner or httpx2.HTTPTransport()
        self._sleep = sleep

    def handle_request(self, request: httpx2.Request) -> httpx2.Response:
        _add_idempotency_key(request)
        request.read()
        refreshed = False
        attempt = 0
        while True:
            request.headers["Authorization"] = f"Bearer {self._tokens.get()}"
            response = self._inner.handle_request(request)
            if response.status_code == 401 and not refreshed:
                refreshed = True
                response.close()
                self._tokens.invalidate()
                continue
            wait = self._policy.wait(response, attempt)
            if wait is None:
                return response
            response.close()
            self._sleep(wait)
            attempt += 1

    def close(self) -> None:
        self._inner.close()


class AsyncTransport(httpx2.AsyncBaseTransport):
    def __init__(
        self,
        tokens: TokenProvider,
        *,
        max_retries: int = 2,
        max_retry_wait: float = 60,
        inner: httpx2.AsyncBaseTransport | None = None,
    ) -> None:
        self._tokens = tokens
        self._policy = _Policy(max_retries, max_retry_wait)
        self._inner = inner or httpx2.AsyncHTTPTransport()

    async def handle_async_request(self, request: httpx2.Request) -> httpx2.Response:
        _add_idempotency_key(request)
        await request.aread()
        refreshed = False
        attempt = 0
        while True:
            request.headers["Authorization"] = f"Bearer {await self._tokens.aget()}"
            response = await self._inner.handle_async_request(request)
            if response.status_code == 401 and not refreshed:
                refreshed = True
                await response.aclose()
                self._tokens.invalidate()
                continue
            wait = self._policy.wait(response, attempt)
            if wait is None:
                return response
            await response.aclose()
            await asyncio.sleep(wait)
            attempt += 1

    async def aclose(self) -> None:
        await self._inner.aclose()
