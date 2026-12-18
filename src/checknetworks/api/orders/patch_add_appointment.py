from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_add_appointment_body import PatchAddAppointmentBody
from ...models.patch_add_appointment_response_200 import PatchAddAppointmentResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    *,
    body: PatchAddAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/nbn/orders/add_appointment",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchAddAppointmentResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchAddAppointmentResponse200.from_dict(response.json())



        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchAddAppointmentResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchAddAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchAddAppointmentResponse200]:
    """ Add an Appointment to an in-flight Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Attaches one of your reserved appointments to one of your orders already
    placed with the carrier, and answers the order. To book an appointment on
    a new order, name it on the Connect instead. The carrier cannot simulate
    this call, so it answers 503 while our carrier testing mode is on. This
    call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PatchAddAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchAddAppointmentResponse200]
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
    body: PatchAddAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchAddAppointmentResponse200 | None:
    """ Add an Appointment to an in-flight Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Attaches one of your reserved appointments to one of your orders already
    placed with the carrier, and answers the order. To book an appointment on
    a new order, name it on the Connect instead. The carrier cannot simulate
    this call, so it answers 503 while our carrier testing mode is on. This
    call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PatchAddAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchAddAppointmentResponse200
     """


    return sync_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PatchAddAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchAddAppointmentResponse200]:
    """ Add an Appointment to an in-flight Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Attaches one of your reserved appointments to one of your orders already
    placed with the carrier, and answers the order. To book an appointment on
    a new order, name it on the Connect instead. The carrier cannot simulate
    this call, so it answers 503 while our carrier testing mode is on. This
    call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PatchAddAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchAddAppointmentResponse200]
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
    body: PatchAddAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchAddAppointmentResponse200 | None:
    """ Add an Appointment to an in-flight Product Order

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Attaches one of your reserved appointments to one of your orders already
    placed with the carrier, and answers the order. To book an appointment on
    a new order, name it on the Connect instead. The carrier cannot simulate
    this call, so it answers 503 while our carrier testing mode is on. This
    call needs an `Idempotency-Key` header.

    Args:
        idempotency_key (str | Unset):
        body (PatchAddAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchAddAppointmentResponse200
     """


    return (await asyncio_detailed(
        client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
