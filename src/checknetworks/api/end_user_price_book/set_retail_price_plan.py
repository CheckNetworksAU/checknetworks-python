from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.set_retail_price_plan_body import SetRetailPricePlanBody
from ...models.set_retail_price_plan_response_200 import SetRetailPricePlanResponse200
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def _get_kwargs(
    item_id: UUID,
    *,
    body: SetRetailPricePlanBody,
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
        "method": "put",
        "url": "/retail/price-book/items/{item_id}/plan".format(item_id=quote(str(item_id), safe=""),),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SetRetailPricePlanResponse200 | None:
    if response.status_code == 200:
        response_200 = SetRetailPricePlanResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | SetRetailPricePlanResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SetRetailPricePlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRetailPricePlanResponse200]:
    """ Set a Product's Default Call Plan

     >**Required Scope(s):** retail:update

    Sets the call plan that prices a voice product's calls for end users whose
    service has no plan of its own. It must be one of your own published call
    plans. Send null to clear it.

    While you bill your end users, clearing it is `422` on `planId` when no
    markup would price those calls on a live service of an end user you bill.
    The error counts those services and names up to five.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailPricePlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRetailPricePlanResponse200]
     """


    kwargs = _get_kwargs(
        item_id=item_id,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SetRetailPricePlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRetailPricePlanResponse200 | None:
    """ Set a Product's Default Call Plan

     >**Required Scope(s):** retail:update

    Sets the call plan that prices a voice product's calls for end users whose
    service has no plan of its own. It must be one of your own published call
    plans. Send null to clear it.

    While you bill your end users, clearing it is `422` on `planId` when no
    markup would price those calls on a live service of an end user you bill.
    The error counts those services and names up to five.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailPricePlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRetailPricePlanResponse200
     """


    return sync_detailed(
        item_id=item_id,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SetRetailPricePlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | SetRetailPricePlanResponse200]:
    """ Set a Product's Default Call Plan

     >**Required Scope(s):** retail:update

    Sets the call plan that prices a voice product's calls for end users whose
    service has no plan of its own. It must be one of your own published call
    plans. Send null to clear it.

    While you bill your end users, clearing it is `422` on `planId` when no
    markup would price those calls on a live service of an end user you bill.
    The error counts those services and names up to five.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailPricePlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SetRetailPricePlanResponse200]
     """


    kwargs = _get_kwargs(
        item_id=item_id,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SetRetailPricePlanBody,
    brand: UUID | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | SetRetailPricePlanResponse200 | None:
    """ Set a Product's Default Call Plan

     >**Required Scope(s):** retail:update

    Sets the call plan that prices a voice product's calls for end users whose
    service has no plan of its own. It must be one of your own published call
    plans. Send null to clear it.

    While you bill your end users, clearing it is `422` on `planId` when no
    markup would price those calls on a live service of an end user you bill.
    The error counts those services and names up to five.

    Args:
        item_id (UUID):
        brand (UUID | Unset):
        idempotency_key (str | Unset):
        body (SetRetailPricePlanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SetRetailPricePlanResponse200
     """


    return (await asyncio_detailed(
        item_id=item_id,
client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
