from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.add_retail_price_body import AddRetailPriceBody
from ...models.add_retail_price_response_201 import AddRetailPriceResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    *,
    body: AddRetailPriceBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    json_brand: str | Unset = UNSET
    if not isinstance(brand, Unset):
        json_brand = str(brand)
    params["brand"] = json_brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/retail/price-book/items",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AddRetailPriceResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AddRetailPriceResponse201.from_dict(response.json())



        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AddRetailPriceResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AddRetailPriceBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddRetailPriceResponse201 | Error]:
    """ Price a Product

     >**Required Scope(s):** retail:create

    Prices a product for your end users. The product must be one of ours on
    sale, and not already in your book. If it is, change its price instead.

    `price` and `setupFee` are **ex-GST** dollar amounts, as the portal takes
    them. GST is added on the end user's invoice under your tax settings.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (AddRetailPriceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddRetailPriceResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: AddRetailPriceBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> AddRetailPriceResponse201 | Error | None:
    """ Price a Product

     >**Required Scope(s):** retail:create

    Prices a product for your end users. The product must be one of ours on
    sale, and not already in your book. If it is, change its price instead.

    `price` and `setupFee` are **ex-GST** dollar amounts, as the portal takes
    them. GST is added on the end user's invoice under your tax settings.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (AddRetailPriceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddRetailPriceResponse201 | Error
     """


    return sync_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AddRetailPriceBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[AddRetailPriceResponse201 | Error]:
    """ Price a Product

     >**Required Scope(s):** retail:create

    Prices a product for your end users. The product must be one of ours on
    sale, and not already in your book. If it is, change its price instead.

    `price` and `setupFee` are **ex-GST** dollar amounts, as the portal takes
    them. GST is added on the end user's invoice under your tax settings.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (AddRetailPriceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AddRetailPriceResponse201 | Error]
     """


    kwargs = _get_kwargs(
        body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AddRetailPriceBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> AddRetailPriceResponse201 | Error | None:
    """ Price a Product

     >**Required Scope(s):** retail:create

    Prices a product for your end users. The product must be one of ours on
    sale, and not already in your book. If it is, change its price instead.

    `price` and `setupFee` are **ex-GST** dollar amounts, as the portal takes
    them. GST is added on the end user's invoice under your tax settings.

    Args:
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (AddRetailPriceBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AddRetailPriceResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
