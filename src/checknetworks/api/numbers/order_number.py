from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.order_number_body import OrderNumberBody
from ...models.order_number_response_202 import OrderNumberResponse202
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: OrderNumberBody,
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
        "url": "/numbers",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | OrderNumberResponse202 | None:
    if response.status_code == 202:
        response_202 = OrderNumberResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | OrderNumberResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: OrderNumberBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | OrderNumberResponse202]:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Orders a number, or a block of 10 or 100, as the portal's Order Numbers
    page does. Send the type. For a geographic number, send the area too. That
    is the `szu`, from `GET /numbers/areas`. Then say where the number goes.
    Send a trunk and the emergency address it is listed at. Or send
    `spare: true` to keep it on no service, routed to Disconnected until you
    route it.

    For a `mobile`, `smsDelivery` is where its texts go once it is live. It
    works for a spare number and in a bundle too.

    To pick the number:

    - A `holdId` from `POST /numbers/holds` orders the number you held.
    - An `offerId` from `GET /numbers/available` orders a number offered
      where we hold none. It is ordered for you now.
    - With neither, you get the next number we hold, or the first complete
      block.

    If an order takes an offered number and then cannot be placed, the `422`
    carries `error.holdId` and `error.heldUntil`. This happens, for example,
    when the trunk's account is on credit hold. Fix the cause and order again
    with that `holdId`. That order takes the same number.

    With `bundle`, the order is recorded as a `draft` in that bundle. Nothing
    is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more. A bundle's numbers are always ones we hold,
    on a trunk.

    We set the order up in the background. The call answers `202` with the
    order and a `Location` to read it from. Poll it until it is `completed` or
    `failed`, or subscribe to `number.orderCompleted` and `number.orderFailed`,
    which carry the order's `externalRef` and `endUser`. The `Idempotency-Key`
    is required, so a retry never orders twice.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrderNumberResponse202]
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
    body: OrderNumberBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | OrderNumberResponse202 | None:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Orders a number, or a block of 10 or 100, as the portal's Order Numbers
    page does. Send the type. For a geographic number, send the area too. That
    is the `szu`, from `GET /numbers/areas`. Then say where the number goes.
    Send a trunk and the emergency address it is listed at. Or send
    `spare: true` to keep it on no service, routed to Disconnected until you
    route it.

    For a `mobile`, `smsDelivery` is where its texts go once it is live. It
    works for a spare number and in a bundle too.

    To pick the number:

    - A `holdId` from `POST /numbers/holds` orders the number you held.
    - An `offerId` from `GET /numbers/available` orders a number offered
      where we hold none. It is ordered for you now.
    - With neither, you get the next number we hold, or the first complete
      block.

    If an order takes an offered number and then cannot be placed, the `422`
    carries `error.holdId` and `error.heldUntil`. This happens, for example,
    when the trunk's account is on credit hold. Fix the cause and order again
    with that `holdId`. That order takes the same number.

    With `bundle`, the order is recorded as a `draft` in that bundle. Nothing
    is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more. A bundle's numbers are always ones we hold,
    on a trunk.

    We set the order up in the background. The call answers `202` with the
    order and a `Location` to read it from. Poll it until it is `completed` or
    `failed`, or subscribe to `number.orderCompleted` and `number.orderFailed`,
    which carry the order's `externalRef` and `endUser`. The `Idempotency-Key`
    is required, so a retry never orders twice.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrderNumberResponse202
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
    body: OrderNumberBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | OrderNumberResponse202]:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Orders a number, or a block of 10 or 100, as the portal's Order Numbers
    page does. Send the type. For a geographic number, send the area too. That
    is the `szu`, from `GET /numbers/areas`. Then say where the number goes.
    Send a trunk and the emergency address it is listed at. Or send
    `spare: true` to keep it on no service, routed to Disconnected until you
    route it.

    For a `mobile`, `smsDelivery` is where its texts go once it is live. It
    works for a spare number and in a bundle too.

    To pick the number:

    - A `holdId` from `POST /numbers/holds` orders the number you held.
    - An `offerId` from `GET /numbers/available` orders a number offered
      where we hold none. It is ordered for you now.
    - With neither, you get the next number we hold, or the first complete
      block.

    If an order takes an offered number and then cannot be placed, the `422`
    carries `error.holdId` and `error.heldUntil`. This happens, for example,
    when the trunk's account is on credit hold. Fix the cause and order again
    with that `holdId`. That order takes the same number.

    With `bundle`, the order is recorded as a `draft` in that bundle. Nothing
    is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more. A bundle's numbers are always ones we hold,
    on a trunk.

    We set the order up in the background. The call answers `202` with the
    order and a `Location` to read it from. Poll it until it is `completed` or
    `failed`, or subscribe to `number.orderCompleted` and `number.orderFailed`,
    which carry the order's `externalRef` and `endUser`. The `Idempotency-Key`
    is required, so a retry never orders twice.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrderNumberResponse202]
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
    body: OrderNumberBody,
    brand: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,

) -> Error | OrderNumberResponse202 | None:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Orders a number, or a block of 10 or 100, as the portal's Order Numbers
    page does. Send the type. For a geographic number, send the area too. That
    is the `szu`, from `GET /numbers/areas`. Then say where the number goes.
    Send a trunk and the emergency address it is listed at. Or send
    `spare: true` to keep it on no service, routed to Disconnected until you
    route it.

    For a `mobile`, `smsDelivery` is where its texts go once it is live. It
    works for a spare number and in a bundle too.

    To pick the number:

    - A `holdId` from `POST /numbers/holds` orders the number you held.
    - An `offerId` from `GET /numbers/available` orders a number offered
      where we hold none. It is ordered for you now.
    - With neither, you get the next number we hold, or the first complete
      block.

    If an order takes an offered number and then cannot be placed, the `422`
    carries `error.holdId` and `error.heldUntil`. This happens, for example,
    when the trunk's account is on credit hold. Fix the cause and order again
    with that `holdId`. That order takes the same number.

    With `bundle`, the order is recorded as a `draft` in that bundle. Nothing
    is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more. A bundle's numbers are always ones we hold,
    on a trunk.

    We set the order up in the background. The call answers `202` with the
    order and a `Location` to read it from. Poll it until it is `completed` or
    `failed`, or subscribe to `number.orderCompleted` and `number.orderFailed`,
    which carry the order's `externalRef` and `endUser`. The `Idempotency-Key`
    is required, so a retry never orders twice.

    Args:
        brand (str | Unset):
        idempotency_key (str | Unset):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrderNumberResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
brand=brand,
idempotency_key=idempotency_key,

    )).parsed
