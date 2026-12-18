from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_residential_line_cancel_quote_response_200 import GetResidentialLineCancelQuoteResponse200
from typing import cast



def _get_kwargs(
    username: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/residential-lines/{username}/cancel-quote".format(username=quote(str(username), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetResidentialLineCancelQuoteResponse200 | None:
    if response.status_code == 200:
        response_200 = GetResidentialLineCancelQuoteResponse200.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetResidentialLineCancelQuoteResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetResidentialLineCancelQuoteResponse200]:
    """ Price a Residential Line Cancel

     >**Required Scope(s):** voice:read

    Prices what `DELETE /residential-lines/{username}` would charge now, from
    the same early termination quotes the cancel bills, so you can show the
    charge before you send it. It also says whether the line's numbers stop
    the cancel. Reading it changes nothing.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLineCancelQuoteResponse200]
     """


    kwargs = _get_kwargs(
        username=username,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetResidentialLineCancelQuoteResponse200 | None:
    """ Price a Residential Line Cancel

     >**Required Scope(s):** voice:read

    Prices what `DELETE /residential-lines/{username}` would charge now, from
    the same early termination quotes the cancel bills, so you can show the
    charge before you send it. It also says whether the line's numbers stop
    the cancel. Reading it changes nothing.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLineCancelQuoteResponse200
     """


    return sync_detailed(
        username=username,
client=client,

    ).parsed

async def asyncio_detailed(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | GetResidentialLineCancelQuoteResponse200]:
    """ Price a Residential Line Cancel

     >**Required Scope(s):** voice:read

    Prices what `DELETE /residential-lines/{username}` would charge now, from
    the same early termination quotes the cancel bills, so you can show the
    charge before you send it. It also says whether the line's numbers stop
    the cancel. Reading it changes nothing.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetResidentialLineCancelQuoteResponse200]
     """


    kwargs = _get_kwargs(
        username=username,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    username: str,
    *,
    client: AuthenticatedClient,

) -> Error | GetResidentialLineCancelQuoteResponse200 | None:
    """ Price a Residential Line Cancel

     >**Required Scope(s):** voice:read

    Prices what `DELETE /residential-lines/{username}` would charge now, from
    the same early termination quotes the cancel bills, so you can show the
    charge before you send it. It also says whether the line's numbers stop
    the cancel. Reading it changes nothing.

    Args:
        username (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetResidentialLineCancelQuoteResponse200
     """


    return (await asyncio_detailed(
        username=username,
client=client,

    )).parsed
