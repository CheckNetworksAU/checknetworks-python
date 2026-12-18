from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_transit_offerings_response_200 import ListTransitOfferingsResponse200
from typing import cast



def _get_kwargs(
    
) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/transit/offerings",
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListTransitOfferingsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListTransitOfferingsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListTransitOfferingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListTransitOfferingsResponse200]:
    """ List IP Transit Offerings

     >**Required Scope(s):** transit:read

    The delivery options you may order IP transit on, by name, as the
    portal's Order IP Transit page offers them. Each is priced for your
    account: the monthly price of each Mbps committed and, where the
    offering may burst, the price of each Mbps of the month's 95th
    percentile above the commit.

    An offering your price book does not price yet answers `priced: false`
    and null prices. Ask us before ordering on it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransitOfferingsResponse200]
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

) -> Error | ListTransitOfferingsResponse200 | None:
    """ List IP Transit Offerings

     >**Required Scope(s):** transit:read

    The delivery options you may order IP transit on, by name, as the
    portal's Order IP Transit page offers them. Each is priced for your
    account: the monthly price of each Mbps committed and, where the
    offering may burst, the price of each Mbps of the month's 95th
    percentile above the commit.

    An offering your price book does not price yet answers `priced: false`
    and null prices. Ask us before ordering on it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransitOfferingsResponse200
     """


    return sync_detailed(
        client=client,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,

) -> Response[Error | ListTransitOfferingsResponse200]:
    """ List IP Transit Offerings

     >**Required Scope(s):** transit:read

    The delivery options you may order IP transit on, by name, as the
    portal's Order IP Transit page offers them. Each is priced for your
    account: the monthly price of each Mbps committed and, where the
    offering may burst, the price of each Mbps of the month's 95th
    percentile above the commit.

    An offering your price book does not price yet answers `priced: false`
    and null prices. Ask us before ordering on it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListTransitOfferingsResponse200]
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

) -> Error | ListTransitOfferingsResponse200 | None:
    """ List IP Transit Offerings

     >**Required Scope(s):** transit:read

    The delivery options you may order IP transit on, by name, as the
    portal's Order IP Transit page offers them. Each is priced for your
    account: the monthly price of each Mbps committed and, where the
    offering may burst, the price of each Mbps of the month's 95th
    percentile above the commit.

    An offering your price book does not price yet answers `priced: false`
    and null prices. Ask us before ordering on it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListTransitOfferingsResponse200
     """


    return (await asyncio_detailed(
        client=client,

    )).parsed
