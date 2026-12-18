from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.opticomm_product import OpticommProduct
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    place: str | Unset = UNSET,
    name: str | Unset = UNSET,
    category: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["place"] = place

    params["name"] = name

    params["category"] = category


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/product",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | list[OpticommProduct] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommProduct.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | list[OpticommProduct]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    name: str | Unset = UNSET,
    category: str | Unset = UNSET,

) -> Response[Error | list[OpticommProduct]]:
    """ Find Services

     >**Required Scope(s):** data:read

    Lists your Opticomm services as the carrier's own `Product` documents.
    The answer is a bare array, like the carrier's npis-product-inventory
    surface. Filter by property (`place`, the OPC #), your reference
    (`name`) or product class (`category`, matched against the document's
    `@type`).

    We don't support `legacyName`, because we hold no legacy names. We
    refuse it instead of silently ignoring it.

    Args:
        place (str | Unset):
        name (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommProduct]]
     """


    kwargs = _get_kwargs(
        place=place,
name=name,
category=category,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    name: str | Unset = UNSET,
    category: str | Unset = UNSET,

) -> Error | list[OpticommProduct] | None:
    """ Find Services

     >**Required Scope(s):** data:read

    Lists your Opticomm services as the carrier's own `Product` documents.
    The answer is a bare array, like the carrier's npis-product-inventory
    surface. Filter by property (`place`, the OPC #), your reference
    (`name`) or product class (`category`, matched against the document's
    `@type`).

    We don't support `legacyName`, because we hold no legacy names. We
    refuse it instead of silently ignoring it.

    Args:
        place (str | Unset):
        name (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommProduct]
     """


    return sync_detailed(
        client=client,
place=place,
name=name,
category=category,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    name: str | Unset = UNSET,
    category: str | Unset = UNSET,

) -> Response[Error | list[OpticommProduct]]:
    """ Find Services

     >**Required Scope(s):** data:read

    Lists your Opticomm services as the carrier's own `Product` documents.
    The answer is a bare array, like the carrier's npis-product-inventory
    surface. Filter by property (`place`, the OPC #), your reference
    (`name`) or product class (`category`, matched against the document's
    `@type`).

    We don't support `legacyName`, because we hold no legacy names. We
    refuse it instead of silently ignoring it.

    Args:
        place (str | Unset):
        name (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommProduct]]
     """


    kwargs = _get_kwargs(
        place=place,
name=name,
category=category,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    name: str | Unset = UNSET,
    category: str | Unset = UNSET,

) -> Error | list[OpticommProduct] | None:
    """ Find Services

     >**Required Scope(s):** data:read

    Lists your Opticomm services as the carrier's own `Product` documents.
    The answer is a bare array, like the carrier's npis-product-inventory
    surface. Filter by property (`place`, the OPC #), your reference
    (`name`) or product class (`category`, matched against the document's
    `@type`).

    We don't support `legacyName`, because we hold no legacy names. We
    refuse it instead of silently ignoring it.

    Args:
        place (str | Unset):
        name (str | Unset):
        category (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommProduct]
     """


    return (await asyncio_detailed(
        client=client,
place=place,
name=name,
category=category,

    )).parsed
