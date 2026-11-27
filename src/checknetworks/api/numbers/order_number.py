from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.order_number_body import OrderNumberBody
from ...models.order_number_response_202 import OrderNumberResponse202
from typing import cast



def _get_kwargs(
    *,
    body: OrderNumberBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/numbers",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | OrderNumberResponse202 | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | OrderNumberResponse202]:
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
    idempotency_key: str,

) -> Response[Error | OrderNumberResponse202]:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Order a number, or a block of 10 or 100, as the portal's Order Numbers page
    does. Say the type and, for a geographic number, the area (`szu`, from
    `GET /numbers/areas`), and where it goes: a trunk and the emergency
    address it is listed at, or `spare: true` to keep it on no service, routed
    to Disconnected until you route it.

    Which number: a `holdId` from `POST /numbers/holds` orders the number you
    held; an `offerId` from `GET /numbers/available` orders a number our
    supplier offered, which is bought now; neither takes the next number (or
    the first complete block) we hold. If an order buys a supplier number and
    then cannot be placed (say, the trunk's account is on credit hold), the
    `422` carries `error.holdId` and `error.heldUntil`: fix the cause and order
    again with that `holdId`, and the number you bought is used, not bought
    again.

    With `bundle`, the order is recorded as a `draft` in that bundle and
    nothing is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more, and a bundle's numbers are always ones we
    hold, on a trunk.

    The order is set up in the background: the answer is `202` with the order
    and a `Location` to read it from. Poll it until it is `completed` or
    `failed`. The `Idempotency-Key` is required, so a retry never orders twice.

    Args:
        idempotency_key (str):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrderNumberResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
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
    idempotency_key: str,

) -> Error | OrderNumberResponse202 | None:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Order a number, or a block of 10 or 100, as the portal's Order Numbers page
    does. Say the type and, for a geographic number, the area (`szu`, from
    `GET /numbers/areas`), and where it goes: a trunk and the emergency
    address it is listed at, or `spare: true` to keep it on no service, routed
    to Disconnected until you route it.

    Which number: a `holdId` from `POST /numbers/holds` orders the number you
    held; an `offerId` from `GET /numbers/available` orders a number our
    supplier offered, which is bought now; neither takes the next number (or
    the first complete block) we hold. If an order buys a supplier number and
    then cannot be placed (say, the trunk's account is on credit hold), the
    `422` carries `error.holdId` and `error.heldUntil`: fix the cause and order
    again with that `holdId`, and the number you bought is used, not bought
    again.

    With `bundle`, the order is recorded as a `draft` in that bundle and
    nothing is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more, and a bundle's numbers are always ones we
    hold, on a trunk.

    The order is set up in the background: the answer is `202` with the order
    and a `Location` to read it from. Poll it until it is `completed` or
    `failed`. The `Idempotency-Key` is required, so a retry never orders twice.

    Args:
        idempotency_key (str):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrderNumberResponse202
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: OrderNumberBody,
    idempotency_key: str,

) -> Response[Error | OrderNumberResponse202]:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Order a number, or a block of 10 or 100, as the portal's Order Numbers page
    does. Say the type and, for a geographic number, the area (`szu`, from
    `GET /numbers/areas`), and where it goes: a trunk and the emergency
    address it is listed at, or `spare: true` to keep it on no service, routed
    to Disconnected until you route it.

    Which number: a `holdId` from `POST /numbers/holds` orders the number you
    held; an `offerId` from `GET /numbers/available` orders a number our
    supplier offered, which is bought now; neither takes the next number (or
    the first complete block) we hold. If an order buys a supplier number and
    then cannot be placed (say, the trunk's account is on credit hold), the
    `422` carries `error.holdId` and `error.heldUntil`: fix the cause and order
    again with that `holdId`, and the number you bought is used, not bought
    again.

    With `bundle`, the order is recorded as a `draft` in that bundle and
    nothing is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more, and a bundle's numbers are always ones we
    hold, on a trunk.

    The order is set up in the background: the answer is `202` with the order
    and a `Location` to read it from. Poll it until it is `completed` or
    `failed`. The `Idempotency-Key` is required, so a retry never orders twice.

    Args:
        idempotency_key (str):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | OrderNumberResponse202]
     """


    kwargs = _get_kwargs(
        body=body,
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
    idempotency_key: str,

) -> Error | OrderNumberResponse202 | None:
    """ Order a Number

     >**Required Scope(s):** voice:create

    Limit: 30 per minute for the account (carrier write).

    Order a number, or a block of 10 or 100, as the portal's Order Numbers page
    does. Say the type and, for a geographic number, the area (`szu`, from
    `GET /numbers/areas`), and where it goes: a trunk and the emergency
    address it is listed at, or `spare: true` to keep it on no service, routed
    to Disconnected until you route it.

    Which number: a `holdId` from `POST /numbers/holds` orders the number you
    held; an `offerId` from `GET /numbers/available` orders a number our
    supplier offered, which is bought now; neither takes the next number (or
    the first complete block) we hold. If an order buys a supplier number and
    then cannot be placed (say, the trunk's account is on credit hold), the
    `422` carries `error.holdId` and `error.heldUntil`: fix the cause and order
    again with that `holdId`, and the number you bought is used, not bought
    again.

    With `bundle`, the order is recorded as a `draft` in that bundle and
    nothing is allocated until the bundle is released. A bundle that has been
    submitted takes nothing more, and a bundle's numbers are always ones we
    hold, on a trunk.

    The order is set up in the background: the answer is `202` with the order
    and a `Location` to read it from. Poll it until it is `completed` or
    `failed`. The `Idempotency-Key` is required, so a retry never orders twice.

    Args:
        idempotency_key (str):
        body (OrderNumberBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | OrderNumberResponse202
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
