from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_data_delayed_order_body import PostDataDelayedOrderBody
from ...models.post_data_delayed_order_response_201 import PostDataDelayedOrderResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostDataDelayedOrderBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data/orders/delayed",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostDataDelayedOrderResponse201 | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostDataDelayedOrderResponse201]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataDelayedOrderResponse201]:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and holds it until `submitTimestamp`. Nothing is
    sent to the carrier until then. You can create only Opticomm orders
    here today. Opticomm is the one network whose delayed lane is ours. For
    nbn, the delayed orders are the carrier's own, at /nbn/orders/delayed.
    Use the Opticomm Service Qualification API first to find the options you
    can select.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. If you leave out `addons`, the plan's default add-ons are
    attached. A list attaches exactly that list. An empty list attaches
    none. Add-ons start billing when the carrier accepts the order, once we
    send it.

    Before submission you can reschedule a Delayed Order, submit it
    immediately, or cancel it at no cost.

    Args:
        idempotency_key (str | Unset):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataDelayedOrderResponse201 | None:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and holds it until `submitTimestamp`. Nothing is
    sent to the carrier until then. You can create only Opticomm orders
    here today. Opticomm is the one network whose delayed lane is ours. For
    nbn, the delayed orders are the carrier's own, at /nbn/orders/delayed.
    Use the Opticomm Service Qualification API first to find the options you
    can select.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. If you leave out `addons`, the plan's default add-ons are
    attached. A list attaches exactly that list. An empty list attaches
    none. Add-ons start billing when the carrier accepts the order, once we
    send it.

    Before submission you can reschedule a Delayed Order, submit it
    immediately, or cancel it at no cost.

    Args:
        idempotency_key (str | Unset):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostDataDelayedOrderResponse201]:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and holds it until `submitTimestamp`. Nothing is
    sent to the carrier until then. You can create only Opticomm orders
    here today. Opticomm is the one network whose delayed lane is ours. For
    nbn, the delayed orders are the carrier's own, at /nbn/orders/delayed.
    Use the Opticomm Service Qualification API first to find the options you
    can select.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. If you leave out `addons`, the plan's default add-ons are
    attached. A list attaches exactly that list. An empty list attaches
    none. Add-ons start billing when the carrier accepts the order, once we
    send it.

    Before submission you can reschedule a Delayed Order, submit it
    immediately, or cancel it at no cost.

    Args:
        idempotency_key (str | Unset):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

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
    idempotency_key: str | Unset = UNSET,

) -> Error | PostDataDelayedOrderResponse201 | None:
    """ Create a Delayed Order

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Places a Connect order and holds it until `submitTimestamp`. Nothing is
    sent to the carrier until then. You can create only Opticomm orders
    here today. Opticomm is the one network whose delayed lane is ours. For
    nbn, the delayed orders are the carrier's own, at /nbn/orders/delayed.
    Use the Opticomm Service Qualification API first to find the options you
    can select.

    The order takes the end user and the add-ons as `POST /data/orders`
    does. If you leave out `addons`, the plan's default add-ons are
    attached. A list attaches exactly that list. An empty list attaches
    none. Add-ons start billing when the carrier accepts the order, once we
    send it.

    Before submission you can reschedule a Delayed Order, submit it
    immediately, or cancel it at no cost.

    Args:
        idempotency_key (str | Unset):
        body (PostDataDelayedOrderBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostDataDelayedOrderResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
