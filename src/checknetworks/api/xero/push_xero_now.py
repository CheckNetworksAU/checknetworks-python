from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.push_xero_now_response_202 import PushXeroNowResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/integrations/xero/push",
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PushXeroNowResponse202 | None:
    if response.status_code == 202:
        response_202 = PushXeroNowResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PushXeroNowResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PushXeroNowResponse202]:
    """ Send to Xero Now

     >**Required Scope(s):** integrations:update

    Sends what is waiting to Xero now, rather than at the nightly push. It is
    the same push as Send Now in the portal. It also retries anything failed,
    sent in part or waiting on a contact.

    The push is queued and the call answers `202` at once. Get Xero Status
    shows the counts and any error once the push has run, usually within a
    minute. A second call while one is queued is the same push. The account's
    Audit Log records each call against the API key that made it.

    The call answers `409` while the account has no working Xero connection.
    It answers `503` when we could not queue the push just now. Nothing was
    sent, so call again shortly.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PushXeroNowResponse202]
     """


    kwargs = _get_kwargs(
        idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PushXeroNowResponse202 | None:
    """ Send to Xero Now

     >**Required Scope(s):** integrations:update

    Sends what is waiting to Xero now, rather than at the nightly push. It is
    the same push as Send Now in the portal. It also retries anything failed,
    sent in part or waiting on a contact.

    The push is queued and the call answers `202` at once. Get Xero Status
    shows the counts and any error once the push has run, usually within a
    minute. A second call while one is queued is the same push. The account's
    Audit Log records each call against the API key that made it.

    The call answers `409` while the account has no working Xero connection.
    It answers `503` when we could not queue the push just now. Nothing was
    sent, so call again shortly.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PushXeroNowResponse202
     """


    return sync_detailed(
        client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PushXeroNowResponse202]:
    """ Send to Xero Now

     >**Required Scope(s):** integrations:update

    Sends what is waiting to Xero now, rather than at the nightly push. It is
    the same push as Send Now in the portal. It also retries anything failed,
    sent in part or waiting on a contact.

    The push is queued and the call answers `202` at once. Get Xero Status
    shows the counts and any error once the push has run, usually within a
    minute. A second call while one is queued is the same push. The account's
    Audit Log records each call against the API key that made it.

    The call answers `409` while the account has no working Xero connection.
    It answers `503` when we could not queue the push just now. Nothing was
    sent, so call again shortly.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PushXeroNowResponse202]
     """


    kwargs = _get_kwargs(
        idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Error | PushXeroNowResponse202 | None:
    """ Send to Xero Now

     >**Required Scope(s):** integrations:update

    Sends what is waiting to Xero now, rather than at the nightly push. It is
    the same push as Send Now in the portal. It also retries anything failed,
    sent in part or waiting on a contact.

    The push is queued and the call answers `202` at once. Get Xero Status
    shows the counts and any error once the push has run, usually within a
    minute. A second call while one is queued is the same push. The account's
    Audit Log records each call against the API key that made it.

    The call answers `409` while the account has no working Xero connection.
    It answers `503` when we could not queue the push just now. Nothing was
    sent, so call again shortly.

    Args:
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PushXeroNowResponse202
     """


    return (await asyncio_detailed(
        client=client,
idempotency_key=idempotency_key,

    )).parsed
