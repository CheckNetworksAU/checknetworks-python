from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.post_reserve_appointment_body import PostReserveAppointmentBody
from ...models.post_reserve_appointment_response_201 import PostReserveAppointmentResponse201
from typing import cast



def _get_kwargs(
    *,
    body: PostReserveAppointmentBody,
    idempotency_key: str,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/nbn/appointments/reserve",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PostReserveAppointmentResponse201 | None:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PostReserveAppointmentResponse201]:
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
    idempotency_key: str,

) -> Response[Error | PostReserveAppointmentResponse201]:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Use
    /appointments/query/new to find an available slot first. A reserved
    install appointment is booked by naming it on a Connect order, or by
    /orders/add_appointment for an order already placed.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it,
    so instead an account may hold at most 5 open install reservations
    (reserved in the last 24 hours and not yet on an order); the sixth is
    refused with `409` until one is attached or cancelled. It is not a rate
    limit, so retrying without releasing one gets the same answer.

    The RSP reference at the carrier is ours: `rspReference` cannot be
    supplied. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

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
    idempotency_key: str,

) -> Error | PostReserveAppointmentResponse201 | None:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Use
    /appointments/query/new to find an available slot first. A reserved
    install appointment is booked by naming it on a Connect order, or by
    /orders/add_appointment for an order already placed.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it,
    so instead an account may hold at most 5 open install reservations
    (reserved in the last 24 hours and not yet on an order); the sixth is
    refused with `409` until one is attached or cancelled. It is not a rate
    limit, so retrying without releasing one gets the same answer.

    The RSP reference at the carrier is ours: `rspReference` cannot be
    supplied. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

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
    idempotency_key: str,

) -> Response[Error | PostReserveAppointmentResponse201]:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Use
    /appointments/query/new to find an available slot first. A reserved
    install appointment is booked by naming it on a Connect order, or by
    /orders/add_appointment for an order already placed.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it,
    so instead an account may hold at most 5 open install reservations
    (reserved in the last 24 hours and not yet on an order); the sixth is
    refused with `409` until one is attached or cancelled. It is not a rate
    limit, so retrying without releasing one gets the same answer.

    The RSP reference at the carrier is ours: `rspReference` cannot be
    supplied. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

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
    idempotency_key: str,

) -> Error | PostReserveAppointmentResponse201 | None:
    """ Create an appointment within NBN

     >**Required Scope(s):** data:create

    Limit: 30 per minute for the account (carrier write).

    Reserves an appointment slot and answers the appointment. Use
    /appointments/query/new to find an available slot first. A reserved
    install appointment is booked by naming it on a Connect order, or by
    /orders/add_appointment for an order already placed.

    A Service Restoration appointment needs one of your services at the
    location. An install appointment comes before the order that books it,
    so instead an account may hold at most 5 open install reservations
    (reserved in the last 24 hours and not yet on an order); the sixth is
    refused with `409` until one is attached or cancelled. It is not a rate
    limit, so retrying without releasing one gets the same answer.

    The RSP reference at the carrier is ours: `rspReference` cannot be
    supplied. This call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str):
        body (PostReserveAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PostReserveAppointmentResponse201
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
