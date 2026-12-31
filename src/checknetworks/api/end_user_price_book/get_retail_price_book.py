from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_retail_price_book_response_200 import GetRetailPriceBookResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    brand: UUID | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/retail/price-book",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetRetailPriceBookResponse200 | None:
    if response.status_code == 200:
        response_200 = GetRetailPriceBookResponse200.from_dict(response.json())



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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetRetailPriceBookResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Response[Error | GetRetailPriceBookResponse200]:
    """ Get the Retail Price Book

     >**Required Scope(s):** retail:read

    Returns your markups and every product you have priced for your end users.
    A product given to an end user bills at the first of these that applies:

    1. The service's own price.
    2. Its price here.
    3. Its type's markup on what we charge you.
    4. Your default markup.
    5. Nothing. The end user's invoice is held for you to approve.

    Only a call plan prices calls.

    The call answers 404 unless your account bills its end users.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRetailPriceBookResponse200]
     """


    kwargs = _get_kwargs(
        brand=brand,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Error | GetRetailPriceBookResponse200 | None:
    """ Get the Retail Price Book

     >**Required Scope(s):** retail:read

    Returns your markups and every product you have priced for your end users.
    A product given to an end user bills at the first of these that applies:

    1. The service's own price.
    2. Its price here.
    3. Its type's markup on what we charge you.
    4. Your default markup.
    5. Nothing. The end user's invoice is held for you to approve.

    Only a call plan prices calls.

    The call answers 404 unless your account bills its end users.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRetailPriceBookResponse200
     """


    return sync_detailed(
        client=client,
brand=brand,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Response[Error | GetRetailPriceBookResponse200]:
    """ Get the Retail Price Book

     >**Required Scope(s):** retail:read

    Returns your markups and every product you have priced for your end users.
    A product given to an end user bills at the first of these that applies:

    1. The service's own price.
    2. Its price here.
    3. Its type's markup on what we charge you.
    4. Your default markup.
    5. Nothing. The end user's invoice is held for you to approve.

    Only a call plan prices calls.

    The call answers 404 unless your account bills its end users.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRetailPriceBookResponse200]
     """


    kwargs = _get_kwargs(
        brand=brand,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,

) -> Error | GetRetailPriceBookResponse200 | None:
    """ Get the Retail Price Book

     >**Required Scope(s):** retail:read

    Returns your markups and every product you have priced for your end users.
    A product given to an end user bills at the first of these that applies:

    1. The service's own price.
    2. Its price here.
    3. Its type's markup on what we charge you.
    4. Your default markup.
    5. Nothing. The end user's invoice is held for you to approve.

    Only a call plan prices calls.

    The call answers 404 unless your account bills its end users.

    Args:
        brand (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRetailPriceBookResponse200
     """


    return (await asyncio_detailed(
        client=client,
brand=brand,

    )).parsed
