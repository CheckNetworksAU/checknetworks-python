from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_colocation_order_body import CreateColocationOrderBody
from ...models.create_colocation_order_response_201 import CreateColocationOrderResponse201
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: CreateColocationOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    params: dict[str, Any] = {}

    params["brand"] = brand


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/colocation/orders",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateColocationOrderResponse201 | Error | None:
    if response.status_code == 201:
        response_201 = CreateColocationOrderResponse201.from_dict(response.json())



        return response_201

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CreateColocationOrderResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateColocationOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateColocationOrderResponse201 | Error]:
    """ Order colocation

     >**Required Scope(s):** colocation:create

    Orders rack space at a site, as the portal's Order Colocation page does.
    We record the order at once and assign the rack and rack units. The
    service then appears on `GET /colocation/services`, and the order's
    `service` names it. Follow the order with `GET /colocation/orders/{id}`,
    or by the `colocation.orderStatusChanged` event.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we fulfil it.
    A reference another of your colocation services holds, or another open
    colocation order holds for its service, is a 422 before anything is
    recorded.

    Give `endUser` to note which of your end users the rack is for. It is a
    label for your own records only. We do not bill the end user for it,
    it is not shown in the end user's portal, and suspending or cutting off
    the end user does not touch it.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason, as a data order is. That covers its credit, an
    onboarding check, or a prepay balance short of the order. A site that
    does not offer colocation answers `422` naming `siteId`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateColocationOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateColocationOrderResponse201 | Error]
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
    body: CreateColocationOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateColocationOrderResponse201 | Error | None:
    """ Order colocation

     >**Required Scope(s):** colocation:create

    Orders rack space at a site, as the portal's Order Colocation page does.
    We record the order at once and assign the rack and rack units. The
    service then appears on `GET /colocation/services`, and the order's
    `service` names it. Follow the order with `GET /colocation/orders/{id}`,
    or by the `colocation.orderStatusChanged` event.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we fulfil it.
    A reference another of your colocation services holds, or another open
    colocation order holds for its service, is a 422 before anything is
    recorded.

    Give `endUser` to note which of your end users the rack is for. It is a
    label for your own records only. We do not bill the end user for it,
    it is not shown in the end user's portal, and suspending or cutting off
    the end user does not touch it.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason, as a data order is. That covers its credit, an
    onboarding check, or a prepay balance short of the order. A site that
    does not offer colocation answers `422` naming `siteId`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateColocationOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateColocationOrderResponse201 | Error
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
    body: CreateColocationOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[CreateColocationOrderResponse201 | Error]:
    """ Order colocation

     >**Required Scope(s):** colocation:create

    Orders rack space at a site, as the portal's Order Colocation page does.
    We record the order at once and assign the rack and rack units. The
    service then appears on `GET /colocation/services`, and the order's
    `service` names it. Follow the order with `GET /colocation/orders/{id}`,
    or by the `colocation.orderStatusChanged` event.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we fulfil it.
    A reference another of your colocation services holds, or another open
    colocation order holds for its service, is a 422 before anything is
    recorded.

    Give `endUser` to note which of your end users the rack is for. It is a
    label for your own records only. We do not bill the end user for it,
    it is not shown in the end user's portal, and suspending or cutting off
    the end user does not touch it.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason, as a data order is. That covers its credit, an
    onboarding check, or a prepay balance short of the order. A site that
    does not offer colocation answers `422` naming `siteId`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateColocationOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateColocationOrderResponse201 | Error]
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
    body: CreateColocationOrderBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> CreateColocationOrderResponse201 | Error | None:
    """ Order colocation

     >**Required Scope(s):** colocation:create

    Orders rack space at a site, as the portal's Order Colocation page does.
    We record the order at once and assign the rack and rack units. The
    service then appears on `GET /colocation/services`, and the order's
    `service` names it. Follow the order with `GET /colocation/orders/{id}`,
    or by the `colocation.orderStatusChanged` event.

    Give `externalRef` and `metadata` to keep your own reference on it. We
    hold them on the order and set them on the service when we fulfil it.
    A reference another of your colocation services holds, or another open
    colocation order holds for its service, is a 422 before anything is
    recorded.

    Give `endUser` to note which of your end users the rack is for. It is a
    label for your own records only. We do not bill the end user for it,
    it is not shown in the end user's portal, and suspending or cutting off
    the end user does not touch it.

    An account that may not place orders is refused with `403 - forbidden`
    and the reason, as a data order is. That covers its credit, an
    onboarding check, or a prepay balance short of the order. A site that
    does not offer colocation answers `422` naming `siteId`.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (CreateColocationOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateColocationOrderResponse201 | Error
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
