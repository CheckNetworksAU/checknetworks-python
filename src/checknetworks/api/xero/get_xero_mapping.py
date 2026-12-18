from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_xero_mapping_response_200 import GetXeroMappingResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/integrations/xero/mapping",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetXeroMappingResponse200 | None:
    if response.status_code == 200:
        response_200 = GetXeroMappingResponse200.from_dict(response.json())



        return response_200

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetXeroMappingResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetXeroMappingResponse200]:
    """ Get Xero Mapping

     >**Required Scope(s):** integrations:read

    The accounts and tax rates your end-user documents go to in Xero, the
    choices your chart of accounts offers for each, and what still stops a
    push.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetXeroMappingResponse200]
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

) -> Error | GetXeroMappingResponse200 | None:
    """ Get Xero Mapping

     >**Required Scope(s):** integrations:read

    The accounts and tax rates your end-user documents go to in Xero, the
    choices your chart of accounts offers for each, and what still stops a
    push.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetXeroMappingResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetXeroMappingResponse200]:
    """ Get Xero Mapping

     >**Required Scope(s):** integrations:read

    The accounts and tax rates your end-user documents go to in Xero, the
    choices your chart of accounts offers for each, and what still stops a
    push.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetXeroMappingResponse200]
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

) -> Error | GetXeroMappingResponse200 | None:
    """ Get Xero Mapping

     >**Required Scope(s):** integrations:read

    The accounts and tax rates your end-user documents go to in Xero, the
    choices your chart of accounts offers for each, and what still stops a
    push.

    The call answers `409` while the account has no working Xero connection.
    It answers `502` when we cannot read Xero just now.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetXeroMappingResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
