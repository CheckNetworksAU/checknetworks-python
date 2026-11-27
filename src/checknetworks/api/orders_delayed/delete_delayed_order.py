from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_delayed_order_response_202 import DeleteDelayedOrderResponse202
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    delayed_order_ref: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/nbn/orders/delayed/{delayed_order_ref}".format(delayed_order_ref=quote(str(delayed_order_ref), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | DeleteDelayedOrderResponse202 | Error | None:
    if response.status_code == 202:
        response_202 = DeleteDelayedOrderResponse202.from_dict(response.json())



        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | DeleteDelayedOrderResponse202 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | DeleteDelayedOrderResponse202 | Error]:
    """ Cancel a Delayed Order

     Cancels a Delayed Order before it submits. This is purely local —
    nothing was ever sent to the carrier, so cancellation is free. A
    409 is returned if the order has just been submitted by the
    scheduler and can no longer be cancelled.

    An order placed with its appointment when it was scheduled (see
    `POST /nbn/orders/delayed`) is already with nbn, which takes no
    withdraw call from us. Cancelling it answers 202: the cancellation is
    asked for, and our team withdraws the order with nbn by hand and lets
    you know when it is done. Asking again answers the same.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteDelayedOrderResponse202 | Error]
     """


    kwargs = _get_kwargs(
        delayed_order_ref=delayed_order_ref,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | DeleteDelayedOrderResponse202 | Error | None:
    """ Cancel a Delayed Order

     Cancels a Delayed Order before it submits. This is purely local —
    nothing was ever sent to the carrier, so cancellation is free. A
    409 is returned if the order has just been submitted by the
    scheduler and can no longer be cancelled.

    An order placed with its appointment when it was scheduled (see
    `POST /nbn/orders/delayed`) is already with nbn, which takes no
    withdraw call from us. Cancelling it answers 202: the cancellation is
    asked for, and our team withdraws the order with nbn by hand and lets
    you know when it is done. Asking again answers the same.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteDelayedOrderResponse202 | Error
     """


    return sync_detailed(
        delayed_order_ref=delayed_order_ref,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[Any | DeleteDelayedOrderResponse202 | Error]:
    """ Cancel a Delayed Order

     Cancels a Delayed Order before it submits. This is purely local —
    nothing was ever sent to the carrier, so cancellation is free. A
    409 is returned if the order has just been submitted by the
    scheduler and can no longer be cancelled.

    An order placed with its appointment when it was scheduled (see
    `POST /nbn/orders/delayed`) is already with nbn, which takes no
    withdraw call from us. Cancelling it answers 202: the cancellation is
    asked for, and our team withdraws the order with nbn by hand and lets
    you know when it is done. Asking again answers the same.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteDelayedOrderResponse202 | Error]
     """


    kwargs = _get_kwargs(
        delayed_order_ref=delayed_order_ref,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    delayed_order_ref: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Any | DeleteDelayedOrderResponse202 | Error | None:
    """ Cancel a Delayed Order

     Cancels a Delayed Order before it submits. This is purely local —
    nothing was ever sent to the carrier, so cancellation is free. A
    409 is returned if the order has just been submitted by the
    scheduler and can no longer be cancelled.

    An order placed with its appointment when it was scheduled (see
    `POST /nbn/orders/delayed`) is already with nbn, which takes no
    withdraw call from us. Cancelling it answers 202: the cancellation is
    asked for, and our team withdraws the order with nbn by hand and lets
    you know when it is done. Asking again answers the same.

    Args:
        delayed_order_ref (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteDelayedOrderResponse202 | Error
     """


    return (await asyncio_detailed(
        delayed_order_ref=delayed_order_ref,
client=client,
idempotency_key=idempotency_key,

    )).parsed
