"""The official Python client for the Check Networks API.

    import checknetworks
    from checknetworks.api.authentication import ping

    cn = checknetworks.create_client(client_id, client_secret, scope=["account:read"])
    print(ping.sync(client=cn).result.account_id)

This file, ``_auth.py`` and ``_transport.py`` are hand-written; ``api/``,
``models/``, ``client.py``, ``errors.py`` and ``types.py`` are generated from
the OpenAPI document.
"""

from __future__ import annotations

import httpx2

from ._auth import AuthError, TokenProvider
from ._transport import AsyncTransport, Transport, retry_after_seconds
from ._version import __version__
from .client import Client

PRODUCTION_BASE_URL = "https://api.checknetworks.tools/v2"
SANDBOX_BASE_URL = "https://api.checknetworks.dev/v2"

__all__ = [
    "PRODUCTION_BASE_URL",
    "SANDBOX_BASE_URL",
    "AsyncTransport",
    "AuthError",
    "CheckNetworksClient",
    "Client",
    "TokenProvider",
    "Transport",
    "__version__",
    "create_client",
    "retry_after_seconds",
]


class CheckNetworksClient(Client):
    """The generated ``Client``, with the ``tokens`` that sign it in.

    A plain subclass, not an attrs one, so it has room for ``tokens``.
    """

    tokens: TokenProvider


def _base_url_for(client_secret: str) -> str:
    if client_secret.startswith("cn_test_"):
        return SANDBOX_BASE_URL
    if client_secret.startswith("cn_live_"):
        return PRODUCTION_BASE_URL
    raise ValueError("Pass base_url: the secret starts with neither cn_test_ (sandbox) nor cn_live_ (production).")


def create_client(
    client_id: str,
    client_secret: str,
    scope: str | list[str] = "",
    *,
    base_url: str | None = None,
    max_retries: int = 2,
    max_retry_wait: float = 60,
    timeout: float = 30,
    raise_on_unexpected_status: bool = True,
) -> CheckNetworksClient:
    """A generated ``Client`` whose every call signs in, keys its writes and waits out Retry-After.

    ``base_url`` defaults from the secret: ``cn_test_`` is the sandbox and
    ``cn_live_`` production. ``scope`` is what the token needs; it carries no
    others. Pass the result as ``client=`` to any function under
    ``checknetworks.api``. ``tokens`` on it is the TokenProvider.
    """
    url = (base_url or _base_url_for(client_secret)).rstrip("/")
    tokens = TokenProvider(
        f"{url}/oauth/token",
        client_id,
        client_secret,
        " ".join(scope) if isinstance(scope, list) else scope,
        timeout=timeout,
    )
    client = CheckNetworksClient(
        base_url=url,
        timeout=httpx2.Timeout(timeout),
        raise_on_unexpected_status=raise_on_unexpected_status,
    )
    client.set_httpx_client(
        httpx2.Client(
            base_url=url,
            timeout=timeout,
            transport=Transport(tokens, max_retries=max_retries, max_retry_wait=max_retry_wait),
        )
    )
    client.set_async_httpx_client(
        httpx2.AsyncClient(
            base_url=url,
            timeout=timeout,
            transport=AsyncTransport(tokens, max_retries=max_retries, max_retry_wait=max_retry_wait),
        )
    )
    client.tokens = tokens
    return client
