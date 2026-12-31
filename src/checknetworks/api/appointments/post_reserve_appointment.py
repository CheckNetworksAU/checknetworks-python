from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_reserve_appointment_body import PostReserveAppointmentBody
from ...models.post_reserve_appointment_response_201 import PostReserveAppointmentResponse201
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PostReserveAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/appointments/reserve",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PostReserveAppointmentResponse201 | None:
    if response.status_code == 201:
        response_201 = PostReserveAppointmentResponse201.from_dict(response.json())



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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PostReserveAppointmentResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PostReserveAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostReserveAppointmentResponse201]:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Find an
    available slot first with /appointments/query/new. To book a reserved
    install appointment, name it on a Connect order. For an order already
    placed, use /orders/add_appointment.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it. So
    instead, an account may hold at most 5 open install reservations, unless
    we have set another number for your account. These are reserved in the
    last 24 hours and not yet on an order. The next one is refused with
    `409`, whose `reason` gives your number, until one is attached or
    cancelled. This is not a rate limit, so retrying without releasing one
    gets the same answer. Opticomm reservations are counted separately.

    The RSP reference at the carrier is ours, so you cannot send
    `rspReference`. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostReserveAppointmentResponse201]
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
    body: PostReserveAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostReserveAppointmentResponse201 | None:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Find an
    available slot first with /appointments/query/new. To book a reserved
    install appointment, name it on a Connect order. For an order already
    placed, use /orders/add_appointment.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it. So
    instead, an account may hold at most 5 open install reservations, unless
    we have set another number for your account. These are reserved in the
    last 24 hours and not yet on an order. The next one is refused with
    `409`, whose `reason` gives your number, until one is attached or
    cancelled. This is not a rate limit, so retrying without releasing one
    gets the same answer. Opticomm reservations are counted separately.

    The RSP reference at the carrier is ours, so you cannot send
    `rspReference`. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostReserveAppointmentResponse201
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PostReserveAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PostReserveAppointmentResponse201]:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Find an
    available slot first with /appointments/query/new. To book a reserved
    install appointment, name it on a Connect order. For an order already
    placed, use /orders/add_appointment.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it. So
    instead, an account may hold at most 5 open install reservations, unless
    we have set another number for your account. These are reserved in the
    last 24 hours and not yet on an order. The next one is refused with
    `409`, whose `reason` gives your number, until one is attached or
    cancelled. This is not a rate limit, so retrying without releasing one
    gets the same answer. Opticomm reservations are counted separately.

    The RSP reference at the carrier is ours, so you cannot send
    `rspReference`. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PostReserveAppointmentResponse201]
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
    body: PostReserveAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PostReserveAppointmentResponse201 | None:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Find an
    available slot first with /appointments/query/new. To book a reserved
    install appointment, name it on a Connect order. For an order already
    placed, use /orders/add_appointment.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it. So
    instead, an account may hold at most 5 open install reservations, unless
    we have set another number for your account. These are reserved in the
    last 24 hours and not yet on an order. The next one is refused with
    `409`, whose `reason` gives your number, until one is attached or
    cancelled. This is not a rate limit, so retrying without releasing one
    gets the same answer. Opticomm reservations are counted separately.

    The RSP reference at the carrier is ours, so you cannot send
    `rspReference`. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostReserveAppointmentResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
