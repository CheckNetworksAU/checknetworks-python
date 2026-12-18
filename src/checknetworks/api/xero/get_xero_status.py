from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_xero_status_response_200 import GetXeroStatusResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/integrations/xero",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetXeroStatusResponse200 | None:
    if response.status_code == 200:
        response_200 = GetXeroStatusResponse200.from_dict(response.json())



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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())



        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetXeroStatusResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetXeroStatusResponse200]:
    """ Get Xero Status

     >**Required Scope(s):** integrations:read

    Shows whether your own Xero connection works, and why an end-user
    invoice, credit note or payment has not reached Xero. It lists the
    mapping problems still to fix and how many entries are waiting, waiting
    on a contact or failed. It also gives the last push and the last error.
    It answers whether or not Xero is connected.

    This is for an account that bills its end users. Any other account gets
    `404`. Connect and disconnect Xero from Integrations in the portal,
    because both need a browser sign-in to Xero.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetXeroStatusResponse200]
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

) -> Error | GetXeroStatusResponse200 | None:
    """ Get Xero Status

     >**Required Scope(s):** integrations:read

    Shows whether your own Xero connection works, and why an end-user
    invoice, credit note or payment has not reached Xero. It lists the
    mapping problems still to fix and how many entries are waiting, waiting
    on a contact or failed. It also gives the last push and the last error.
    It answers whether or not Xero is connected.

    This is for an account that bills its end users. Any other account gets
    `404`. Connect and disconnect Xero from Integrations in the portal,
    because both need a browser sign-in to Xero.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetXeroStatusResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetXeroStatusResponse200]:
    """ Get Xero Status

     >**Required Scope(s):** integrations:read

    Shows whether your own Xero connection works, and why an end-user
    invoice, credit note or payment has not reached Xero. It lists the
    mapping problems still to fix and how many entries are waiting, waiting
    on a contact or failed. It also gives the last push and the last error.
    It answers whether or not Xero is connected.

    This is for an account that bills its end users. Any other account gets
    `404`. Connect and disconnect Xero from Integrations in the portal,
    because both need a browser sign-in to Xero.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetXeroStatusResponse200]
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

) -> Error | GetXeroStatusResponse200 | None:
    """ Get Xero Status

     >**Required Scope(s):** integrations:read

    Shows whether your own Xero connection works, and why an end-user
    invoice, credit note or payment has not reached Xero. It lists the
    mapping problems still to fix and how many entries are waiting, waiting
    on a contact or failed. It also gives the last push and the last error.
    It answers whether or not Xero is connected.

    This is for an account that bills its end users. Any other account gets
    `404`. Connect and disconnect Xero from Integrations in the portal,
    because both need a browser sign-in to Xero.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetXeroStatusResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
