from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_recently_disconnected_products_product_type import check_get_recently_disconnected_products_product_type
from ...models.get_recently_disconnected_products_product_type import GetRecentlyDisconnectedProductsProductType
from ...models.get_recently_disconnected_products_tech_type import check_get_recently_disconnected_products_tech_type
from ...models.get_recently_disconnected_products_tech_type import GetRecentlyDisconnectedProductsTechType
from ...models.list_products import ListProducts
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    product_type: GetRecentlyDisconnectedProductsProductType | Unset = UNSET,
    tech_type: GetRecentlyDisconnectedProductsTechType | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_product_type: str | Unset = UNSET
    if not isinstance(product_type, Unset):
        json_product_type = product_type

    params["productType"] = json_product_type

    json_tech_type: str | Unset = UNSET
    if not isinstance(tech_type, Unset):
        json_tech_type = tech_type

    params["techType"] = json_tech_type


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/products/recently_disconnected",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ListProducts | None:
    if response.status_code == 200:
        response_200 = ListProducts.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ListProducts]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    product_type: GetRecentlyDisconnectedProductsProductType | Unset = UNSET,
    tech_type: GetRecentlyDisconnectedProductsTechType | Unset = UNSET,

) -> Response[Error | ListProducts]:
    """ List Product Instances disconnected in the past seven days

     Lists your account's NBN services disconnected in the past seven days.

    Args:
        product_type (GetRecentlyDisconnectedProductsProductType | Unset):
        tech_type (GetRecentlyDisconnectedProductsTechType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProducts]
     """


    kwargs = _get_kwargs(
        product_type=product_type,
tech_type=tech_type,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    product_type: GetRecentlyDisconnectedProductsProductType | Unset = UNSET,
    tech_type: GetRecentlyDisconnectedProductsTechType | Unset = UNSET,

) -> Error | ListProducts | None:
    """ List Product Instances disconnected in the past seven days

     Lists your account's NBN services disconnected in the past seven days.

    Args:
        product_type (GetRecentlyDisconnectedProductsProductType | Unset):
        tech_type (GetRecentlyDisconnectedProductsTechType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProducts
     """


    return sync_detailed(
        client=client,
product_type=product_type,
tech_type=tech_type,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    product_type: GetRecentlyDisconnectedProductsProductType | Unset = UNSET,
    tech_type: GetRecentlyDisconnectedProductsTechType | Unset = UNSET,

) -> Response[Error | ListProducts]:
    """ List Product Instances disconnected in the past seven days

     Lists your account's NBN services disconnected in the past seven days.

    Args:
        product_type (GetRecentlyDisconnectedProductsProductType | Unset):
        tech_type (GetRecentlyDisconnectedProductsTechType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProducts]
     """


    kwargs = _get_kwargs(
        product_type=product_type,
tech_type=tech_type,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    product_type: GetRecentlyDisconnectedProductsProductType | Unset = UNSET,
    tech_type: GetRecentlyDisconnectedProductsTechType | Unset = UNSET,

) -> Error | ListProducts | None:
    """ List Product Instances disconnected in the past seven days

     Lists your account's NBN services disconnected in the past seven days.

    Args:
        product_type (GetRecentlyDisconnectedProductsProductType | Unset):
        tech_type (GetRecentlyDisconnectedProductsTechType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProducts
     """


    return (await asyncio_detailed(
        client=client,
product_type=product_type,
tech_type=tech_type,

    )).parsed
