from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_delayed_order_body import PostDataDelayedOrderBody
from ...models.post_data_delayed_order_response_201 import PostDataDelayedOrderResponse201
from typing import cast



def _get_kwargs(
    *,
    body: PostDataDelayedOrderBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/orders/delayed",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostDataDelayedOrderResponse201 | None:
    if response.status_code == 201:
        response_201 = PostDataDelayedOrderResponse201.from_dict(response.json())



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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())



        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostDataDelayedOrderResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataDelayedOrderBody,
    idempotency_key: str,

) -> Response[Error | PostDataDelayedOrderResponse201]:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and HOLDS it until `submitTimestamp` —
    nothing is sent to the carrier until then. Creation is
    Opticomm-shaped today (the one network whose delayed lane is Check
    Networks' own; nbn delayed orders are the carrier's surface at
    /nbn/orders/delayed). Use the Opticomm Service Qualification API to
    find selectable options first.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. Left out, `addons` attaches the plan's default add-ons; a list
    attaches exactly that list; an empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    Delayed Orders can be rescheduled, submitted immediately, or
    cancelled (at no cost) any time before submission.

    Args:
        idempotency_key (str):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataDelayedOrderResponse201]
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
    body: PostDataDelayedOrderBody,
    idempotency_key: str,

) -> Error | PostDataDelayedOrderResponse201 | None:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and HOLDS it until `submitTimestamp` —
    nothing is sent to the carrier until then. Creation is
    Opticomm-shaped today (the one network whose delayed lane is Check
    Networks' own; nbn delayed orders are the carrier's surface at
    /nbn/orders/delayed). Use the Opticomm Service Qualification API to
    find selectable options first.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. Left out, `addons` attaches the plan's default add-ons; a list
    attaches exactly that list; an empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    Delayed Orders can be rescheduled, submitted immediately, or
    cancelled (at no cost) any time before submission.

    Args:
        idempotency_key (str):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataDelayedOrderResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostDataDelayedOrderBody,
    idempotency_key: str,

) -> Response[Error | PostDataDelayedOrderResponse201]:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and HOLDS it until `submitTimestamp` —
    nothing is sent to the carrier until then. Creation is
    Opticomm-shaped today (the one network whose delayed lane is Check
    Networks' own; nbn delayed orders are the carrier's surface at
    /nbn/orders/delayed). Use the Opticomm Service Qualification API to
    find selectable options first.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. Left out, `addons` attaches the plan's default add-ons; a list
    attaches exactly that list; an empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    Delayed Orders can be rescheduled, submitted immediately, or
    cancelled (at no cost) any time before submission.

    Args:
        idempotency_key (str):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostDataDelayedOrderResponse201]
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
    body: PostDataDelayedOrderBody,
    idempotency_key: str,

) -> Error | PostDataDelayedOrderResponse201 | None:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and HOLDS it until `submitTimestamp` —
    nothing is sent to the carrier until then. Creation is
    Opticomm-shaped today (the one network whose delayed lane is Check
    Networks' own; nbn delayed orders are the carrier's surface at
    /nbn/orders/delayed). Use the Opticomm Service Qualification API to
    find selectable options first.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. Left out, `addons` attaches the plan's default add-ons; a list
    attaches exactly that list; an empty list attaches none. Add-ons start
    billing when the carrier accepts the order, once it is sent.

    Delayed Orders can be rescheduled, submitted immediately, or
    cancelled (at no cost) any time before submission.

    Args:
        idempotency_key (str):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataDelayedOrderResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
