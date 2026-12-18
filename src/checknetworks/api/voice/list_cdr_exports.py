from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_cdr_exports_response_200 import ListCdrExportsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/voice/cdrs/exports",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListCdrExportsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCdrExportsResponse200.from_dict(response.json())



        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListCdrExportsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListCdrExportsResponse200]:
    """ List Scheduled Call Record Exports

     >**Required Scope(s):** voice:read

    Returns the scheduled call record exports, daily and monthly, each on or
    off, as the portal's SFTP Access card shows them. Exports land on our
    SFTP server under your SFTP login.

    `sftpLogin` says whether you have a login and gives its username. You
    create, rotate and withdraw the login in the portal only. The password is
    never returned. When we cannot read the login's state right now, `exists`
    and `username` are `null`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCdrExportsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,

) -> Error | ListCdrExportsResponse200 | None:
    """ List Scheduled Call Record Exports

     >**Required Scope(s):** voice:read

    Returns the scheduled call record exports, daily and monthly, each on or
    off, as the portal's SFTP Access card shows them. Exports land on our
    SFTP server under your SFTP login.

    `sftpLogin` says whether you have a login and gives its username. You
    create, rotate and withdraw the login in the portal only. The password is
    never returned. When we cannot read the login's state right now, `exists`
    and `username` are `null`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCdrExportsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListCdrExportsResponse200]:
    """ List Scheduled Call Record Exports

     >**Required Scope(s):** voice:read

    Returns the scheduled call record exports, daily and monthly, each on or
    off, as the portal's SFTP Access card shows them. Exports land on our
    SFTP server under your SFTP login.

    `sftpLogin` says whether you have a login and gives its username. You
    create, rotate and withdraw the login in the portal only. The password is
    never returned. When we cannot read the login's state right now, `exists`
    and `username` are `null`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListCdrExportsResponse200]
     """


    kwargs = _get_kwargs(
        
    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,

) -> Error | ListCdrExportsResponse200 | None:
    """ List Scheduled Call Record Exports

     >**Required Scope(s):** voice:read

    Returns the scheduled call record exports, daily and monthly, each on or
    off, as the portal's SFTP Access card shows them. Exports land on our
    SFTP server under your SFTP login.

    `sftpLogin` says whether you have a login and gives its username. You
    create, rotate and withdraw the login in the portal only. The password is
    never returned. When we cannot read the login's state right now, `exists`
    and `username` are `null`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListCdrExportsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
