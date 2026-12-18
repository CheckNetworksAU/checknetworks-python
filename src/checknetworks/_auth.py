"""Token fetch and refresh, by the client-credentials grant. Hand-written.

A token lasts an hour. Asking for one per call would run into POST
/oauth/token's own limit of 30 a minute, so the token is kept until shortly
before it expires.
"""

from __future__ import annotations

import asyncio
import threading
import time
from collections.abc import Callable

import httpx2


class AuthError(Exception):
    """POST /oauth/token refused the credentials.

    ``body`` is the OAuth2 error (``invalid_client``, ``unsupported_grant_type``)
    or, for a 403 such as ``ip_not_allowed``, the API's own error body.
    """

    def __init__(self, status: int, body: str) -> None:
        super().__init__(f"Check Networks refused the token request ({status}): {body}")
        self.status = status
        self.body = body


class TokenProvider:
    """Holds the current access token, and fetches a new one when it is due."""

    def __init__(
        self,
        token_url: str,
        client_id: str,
        client_secret: str,
        scope: str = "",
        *,
        refresh_margin: float = 60,
        timeout: float = 30,
        clock: Callable[[], float] = time.time,
    ) -> None:
        self._token_url = token_url
        self._body = {
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret,
        }
        if scope:
            self._body["scope"] = scope
        self._refresh_margin = refresh_margin
        self._timeout = timeout
        self._clock = clock
        self._token: str | None = None
        self._expires_at = 0.0
        self._lock = threading.Lock()
        self._async_lock: asyncio.Lock | None = None
        self.scopes: list[str] = []
        """The scopes the current token carries. It can be narrower than asked
        for: check it first when a call answers 403."""

    def _due(self) -> bool:
        return self._token is None or self._clock() >= self._expires_at - self._refresh_margin

    def get(self) -> str:
        """The current token, fetching a new one when it is missing or about to expire."""
        with self._lock:
            if self._due():
                with httpx2.Client(timeout=self._timeout) as http:
                    self._store(http.post(self._token_url, json=self._body, headers={"Accept": "application/json"}))
            return self._token or ""

    async def aget(self) -> str:
        """``get()``, for the async client."""
        if self._async_lock is None:
            self._async_lock = asyncio.Lock()
        async with self._async_lock:
            if self._due():
                async with httpx2.AsyncClient(timeout=self._timeout) as http:
                    self._store(await http.post(self._token_url, json=self._body, headers={"Accept": "application/json"}))
            return self._token or ""

    def invalidate(self) -> None:
        """Drops the token, so the next call fetches a new one (after a 401)."""
        self._token = None
        self._expires_at = 0.0

    def _store(self, response: httpx2.Response) -> None:
        try:
            data = response.json()
        except ValueError:
            data = None
        if response.status_code != 200 or not isinstance(data, dict) or not isinstance(data.get("access_token"), str):
            raise AuthError(response.status_code, response.text)
        self._token = data["access_token"]
        self._expires_at = self._clock() + float(data.get("expires_in") or 3600)
        self.scopes = [s for s in str(data.get("scope") or "").split(" ") if s]
