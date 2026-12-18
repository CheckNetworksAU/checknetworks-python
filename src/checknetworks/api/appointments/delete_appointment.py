from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.delete_appointment_response_200 import DeleteAppointmentResponse200
from ...models.error import Error
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    appointment_id: str,
    *,
    idempotency_key: str | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key



    

    

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/nbn/appointments/appointment/{appointment_id}".format(appointment_id=quote(str(appointment_id), safe=""),),
    }


    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DeleteAppointmentResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteAppointmentResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[DeleteAppointmentResponse200 | Error]:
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
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteAppointmentResponse200 | Error]:
    """ Remove an Appointment with NBN

     >**Required Scope(s):** data:delete

    Limit: 30 per minute for the account (carrier write).

    Cancels one of your appointments and answers the carrier's reply. This
    call needs an `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAppointmentResponse200 | Error]
     """


    kwargs = _get_kwargs(
        appointment_id=appointment_id,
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
    idempotency_key: str | Unset = UNSET,

) -> DeleteAppointmentResponse200 | Error | None:
    """ Remove an Appointment with NBN

     >**Required Scope(s):** data:delete

    Limit: 30 per minute for the account (carrier write).

    Cancels one of your appointments and answers the carrier's reply. This
    call needs an `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAppointmentResponse200 | Error
     """


    return sync_detailed(
        appointment_id=appointment_id,
client=client,
idempotency_key=idempotency_key,

    ).parsed

async def asyncio_detailed(
    appointment_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,

) -> Response[DeleteAppointmentResponse200 | Error]:
    """ Remove an Appointment with NBN

     >**Required Scope(s):** data:delete

    Limit: 30 per minute for the account (carrier write).

    Cancels one of your appointments and answers the carrier's reply. This
    call needs an `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteAppointmentResponse200 | Error]
     """


    kwargs = _get_kwargs(
        appointment_id=appointment_id,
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
    idempotency_key: str | Unset = UNSET,

) -> DeleteAppointmentResponse200 | Error | None:
    """ Remove an Appointment with NBN

     >**Required Scope(s):** data:delete

    Limit: 30 per minute for the account (carrier write).

    Cancels one of your appointments and answers the carrier's reply. This
    call needs an `Idempotency-Key` header.

    Args:
        appointment_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteAppointmentResponse200 | Error
     """


    return (await asyncio_detailed(
        appointment_id=appointment_id,
client=client,
idempotency_key=idempotency_key,

    )).parsed
