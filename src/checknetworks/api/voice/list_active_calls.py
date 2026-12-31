from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_active_calls_response_200 import ListActiveCallsResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    trunk: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["trunk"] = trunk

    params["cursor"] = cursor

    params["perPage"] = per_page

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/voice/calls/active",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListActiveCallsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListActiveCallsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListActiveCallsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    trunk: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListActiveCallsResponse200]:
    """ List Live Calls

     >**Required Scope(s):** voice:read

    Returns the calls up now on your trunks, oldest first. The trunk page of
    the portal lists them under Concurrency. Filter to one trunk with `trunk`.

    A call to an emergency number (000, 112 or 106, or 111 from a New
    Zealand trunk) is listed with
    `emergency: true`. It is never hung up. `POST /voice/calls/{callId}/hangup`
    refuses it with `422 emergency_call`.

    Follow `nextCursor` for the next page until it is `null`.

    Args:
        trunk (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListActiveCallsResponse200]
     """


    kwargs = _get_kwargs(
        trunk=trunk,
cursor=cursor,
per_page=per_page,
brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    trunk: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListActiveCallsResponse200 | None:
    """ List Live Calls

     >**Required Scope(s):** voice:read

    Returns the calls up now on your trunks, oldest first. The trunk page of
    the portal lists them under Concurrency. Filter to one trunk with `trunk`.

    A call to an emergency number (000, 112 or 106, or 111 from a New
    Zealand trunk) is listed with
    `emergency: true`. It is never hung up. `POST /voice/calls/{callId}/hangup`
    refuses it with `422 emergency_call`.

    Follow `nextCursor` for the next page until it is `null`.

    Args:
        trunk (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListActiveCallsResponse200
     """


    return sync_detailed(
        client=client,
trunk=trunk,
cursor=cursor,
per_page=per_page,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    trunk: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Response[Error | ListActiveCallsResponse200]:
    """ List Live Calls

     >**Required Scope(s):** voice:read

    Returns the calls up now on your trunks, oldest first. The trunk page of
    the portal lists them under Concurrency. Filter to one trunk with `trunk`.

    A call to an emergency number (000, 112 or 106, or 111 from a New
    Zealand trunk) is listed with
    `emergency: true`. It is never hung up. `POST /voice/calls/{callId}/hangup`
    refuses it with `422 emergency_call`.

    Follow `nextCursor` for the next page until it is `null`.

    Args:
        trunk (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListActiveCallsResponse200]
     """


    kwargs = _get_kwargs(
        trunk=trunk,
cursor=cursor,
per_page=per_page,
brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    trunk: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    per_page: int | Unset = 50,
    brand: str | Unset = UNSET,

) -> Error | ListActiveCallsResponse200 | None:
    """ List Live Calls

     >**Required Scope(s):** voice:read

    Returns the calls up now on your trunks, oldest first. The trunk page of
    the portal lists them under Concurrency. Filter to one trunk with `trunk`.

    A call to an emergency number (000, 112 or 106, or 111 from a New
    Zealand trunk) is listed with
    `emergency: true`. It is never hung up. `POST /voice/calls/{callId}/hangup`
    refuses it with `422 emergency_call`.

    Follow `nextCursor` for the next page until it is `null`.

    Args:
        trunk (str | Unset):
        cursor (str | Unset):
        per_page (int | Unset):  Default: 50.
        brand (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListActiveCallsResponse200
     """


    return (await asyncio_detailed(
        client=client,
trunk=trunk,
cursor=cursor,
per_page=per_page,
brand=brand,

    )).parsed
