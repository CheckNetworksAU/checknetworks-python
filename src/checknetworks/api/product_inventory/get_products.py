from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_products_product_type import check_get_products_product_type
from ...models.get_products_product_type import GetProductsProductType
from ...models.get_products_status import check_get_products_status
from ...models.get_products_status import GetProductsStatus
from ...models.get_products_tech_type import check_get_products_tech_type
from ...models.get_products_tech_type import GetProductsTechType
from ...models.list_products import ListProducts
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    status: GetProductsStatus | Unset = 'Active',
    product_type: GetProductsProductType | Unset = UNSET,
    tech_type: GetProductsTechType | Unset = UNSET,
    customer_ref: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_product_type: str | Unset = UNSET
    if not isinstance(product_type, Unset):
        json_product_type = product_type

    params["productType"] = json_product_type

    json_tech_type: str | Unset = UNSET
    if not isinstance(tech_type, Unset):
        json_tech_type = tech_type

    params["techType"] = json_tech_type

    params["customerRef"] = customer_ref


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/products",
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
    status: GetProductsStatus | Unset = 'Active',
    product_type: GetProductsProductType | Unset = UNSET,
    tech_type: GetProductsTechType | Unset = UNSET,
    customer_ref: str | Unset = UNSET,

) -> Response[Error | ListProducts]:
    """ List Product Instances

    Args:
        status (GetProductsStatus | Unset):  Default: 'Active'.
        product_type (GetProductsProductType | Unset):
        tech_type (GetProductsTechType | Unset):
        customer_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProducts]
     """


    kwargs = _get_kwargs(
        status=status,
product_type=product_type,
tech_type=tech_type,
customer_ref=customer_ref,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    status: GetProductsStatus | Unset = 'Active',
    product_type: GetProductsProductType | Unset = UNSET,
    tech_type: GetProductsTechType | Unset = UNSET,
    customer_ref: str | Unset = UNSET,

) -> Error | ListProducts | None:
    """ List Product Instances

    Args:
        status (GetProductsStatus | Unset):  Default: 'Active'.
        product_type (GetProductsProductType | Unset):
        tech_type (GetProductsTechType | Unset):
        customer_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProducts
     """


    return sync_detailed(
        client=client,
status=status,
product_type=product_type,
tech_type=tech_type,
customer_ref=customer_ref,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: GetProductsStatus | Unset = 'Active',
    product_type: GetProductsProductType | Unset = UNSET,
    tech_type: GetProductsTechType | Unset = UNSET,
    customer_ref: str | Unset = UNSET,

) -> Response[Error | ListProducts]:
    """ List Product Instances

    Args:
        status (GetProductsStatus | Unset):  Default: 'Active'.
        product_type (GetProductsProductType | Unset):
        tech_type (GetProductsTechType | Unset):
        customer_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProducts]
     """


    kwargs = _get_kwargs(
        status=status,
product_type=product_type,
tech_type=tech_type,
customer_ref=customer_ref,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    status: GetProductsStatus | Unset = 'Active',
    product_type: GetProductsProductType | Unset = UNSET,
    tech_type: GetProductsTechType | Unset = UNSET,
    customer_ref: str | Unset = UNSET,

) -> Error | ListProducts | None:
    """ List Product Instances

    Args:
        status (GetProductsStatus | Unset):  Default: 'Active'.
        product_type (GetProductsProductType | Unset):
        tech_type (GetProductsTechType | Unset):
        customer_ref (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProducts
     """


    return (await asyncio_detailed(
        client=client,
status=status,
product_type=product_type,
tech_type=tech_type,
customer_ref=customer_ref,

    )).parsed
