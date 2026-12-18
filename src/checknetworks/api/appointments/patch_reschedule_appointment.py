from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_reschedule_appointment_body import PatchRescheduleAppointmentBody
from ...models.patch_reschedule_appointment_response_200 import PatchRescheduleAppointmentResponse200
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    appointment_id: str,
    *,
    body: PatchRescheduleAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/nbn/appointments/appointment/{appointment_id}/reschedule".format(appointment_id=quote(str(appointment_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PatchRescheduleAppointmentResponse200 | None:
    if response.status_code == 200:
        response_200 = PatchRescheduleAppointmentResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PatchRescheduleAppointmentResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    appointment_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchRescheduleAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchRescheduleAppointmentResponse200]:
    """ Reschedule an Appointment with NBN

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Moves one of your appointments to another slot. Find an available
    timeslot with the /appointments/query/reschedule API. This call needs an
    `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):
        body (PatchRescheduleAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchRescheduleAppointmentResponse200]
     """


    kwargs = _get_kwargs(
        appointment_id=appointment_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    appointment_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchRescheduleAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchRescheduleAppointmentResponse200 | None:
    """ Reschedule an Appointment with NBN

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Moves one of your appointments to another slot. Find an available
    timeslot with the /appointments/query/reschedule API. This call needs an
    `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):
        body (PatchRescheduleAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchRescheduleAppointmentResponse200
     """


    return sync_detailed(
        appointment_id=appointment_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    appointment_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchRescheduleAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Response[Error | PatchRescheduleAppointmentResponse200]:
    """ Reschedule an Appointment with NBN

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Moves one of your appointments to another slot. Find an available
    timeslot with the /appointments/query/reschedule API. This call needs an
    `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):
        body (PatchRescheduleAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PatchRescheduleAppointmentResponse200]
     """


    kwargs = _get_kwargs(
        appointment_id=appointment_id,
body=body,
idempotency_key=idempotency_key,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    appointment_id: str,
    *,
    client: AuthenticatedClient,
    body: PatchRescheduleAppointmentBody,
    idempotency_key: str | Unset = UNSET,

) -> Error | PatchRescheduleAppointmentResponse200 | None:
    """ Reschedule an Appointment with NBN

     >**Required Scope(s):** data:update

    Limit: 30 per minute for the account (carrier write).

    Moves one of your appointments to another slot. Find an available
    timeslot with the /appointments/query/reschedule API. This call needs an
    `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):
        body (PatchRescheduleAppointmentBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PatchRescheduleAppointmentResponse200
     """


    return (await asyncio_detailed(
        appointment_id=appointment_id,
client=client,
body=body,
idempotency_key=idempotency_key,

    )).parsed
