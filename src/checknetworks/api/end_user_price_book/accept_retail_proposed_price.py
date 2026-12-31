from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.accept_retail_proposed_price_response_201 import AcceptRetailProposedPriceResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    product_id: UUID,
    *,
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
        "url": "/retail/price-book/unpriced/{product_id}/accept".format(product_id=quote(str(product_id), safe=""),),
        "params": params,
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AcceptRetailProposedPriceResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = AcceptRetailProposedPriceResponse201.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[AcceptRetailProposedPriceResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[AcceptRetailProposedPriceResponse201 | Error]:
    """ Accept a Proposed Price

     >**Required Scope(s):** retail:create

    Writes a queued product's proposed price into your price book from today,
    as a price of your own. The proposed price is your default markup's. The
    product leaves the queue. A product nothing prices has no proposal, so the
    call is refused with 422. Price it with `POST /retail/price-book/items`.

    Args:
        product_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptRetailProposedPriceResponse201 | Error]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> AcceptRetailProposedPriceResponse201 | Error | None:
    """ Accept a Proposed Price

     >**Required Scope(s):** retail:create

    Writes a queued product's proposed price into your price book from today,
    as a price of your own. The proposed price is your default markup's. The
    product leaves the queue. A product nothing prices has no proposal, so the
    call is refused with 422. Price it with `POST /retail/price-book/items`.

    Args:
        product_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptRetailProposedPriceResponse201 | Error
     """


    return sync_detailed(
        product_id=product_id,
client=client,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[AcceptRetailProposedPriceResponse201 | Error]:
    """ Accept a Proposed Price

     >**Required Scope(s):** retail:create

    Writes a queued product's proposed price into your price book from today,
    as a price of your own. The proposed price is your default markup's. The
    product leaves the queue. A product nothing prices has no proposal, so the
    call is refused with 422. Price it with `POST /retail/price-book/items`.

    Args:
        product_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptRetailProposedPriceResponse201 | Error]
     """


    kwargs = _get_kwargs(
        product_id=product_id,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> AcceptRetailProposedPriceResponse201 | Error | None:
    """ Accept a Proposed Price

     >**Required Scope(s):** retail:create

    Writes a queued product's proposed price into your price book from today,
    as a price of your own. The proposed price is your default markup's. The
    product leaves the queue. A product nothing prices has no proposal, so the
    call is refused with 422. Price it with `POST /retail/price-book/items`.

    Args:
        product_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptRetailProposedPriceResponse201 | Error
     """


    return (await asyncio_detailed(
        product_id=product_id,
client=client,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
