from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_opticomm_appointments_status import check_get_opticomm_appointments_status
from ...models.get_opticomm_appointments_status import GetOpticommAppointmentsStatus
from ...models.opticomm_appointment import OpticommAppointment
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    place: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    status: GetOpticommAppointmentsStatus | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["place"] = place

    params["externalId"] = external_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_start_date_time: str | Unset = UNSET
    if not isinstance(start_date_time, Unset):
        json_start_date_time = start_date_time.isoformat()
    params["startDateTime"] = json_start_date_time

    json_end_date_time: str | Unset = UNSET
    if not isinstance(end_date_time, Unset):
        json_end_date_time = end_date_time.isoformat()
    params["endDateTime"] = json_end_date_time


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/appointments",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | list[OpticommAppointment] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommAppointment.from_dict(response_200_item_data)



            response_200.append(response_200_item)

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | list[OpticommAppointment]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    status: GetOpticommAppointmentsStatus | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Response[Error | list[OpticommAppointment]]:
    """ Find Appointments

     >**Required Scope(s):** data:read

    Lists your Opticomm appointments as the carrier's own `Appointment`
    documents. The answer is a bare array, newest first. We serve it from the
    documents we hold, so there is no call to the carrier. Filter by
    property (`place`), your reference (`externalId`), `status` (the
    carrier's vocabulary, such as RESERVED), or a slot-start window
    (`startDateTime` and `endDateTime`).

    Args:
        place (str | Unset):
        external_id (str | Unset):
        status (GetOpticommAppointmentsStatus | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommAppointment]]
     """


    kwargs = _get_kwargs(
        place=place,
external_id=external_id,
status=status,
start_date_time=start_date_time,
end_date_time=end_date_time,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    status: GetOpticommAppointmentsStatus | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Error | list[OpticommAppointment] | None:
    """ Find Appointments

     >**Required Scope(s):** data:read

    Lists your Opticomm appointments as the carrier's own `Appointment`
    documents. The answer is a bare array, newest first. We serve it from the
    documents we hold, so there is no call to the carrier. Filter by
    property (`place`), your reference (`externalId`), `status` (the
    carrier's vocabulary, such as RESERVED), or a slot-start window
    (`startDateTime` and `endDateTime`).

    Args:
        place (str | Unset):
        external_id (str | Unset):
        status (GetOpticommAppointmentsStatus | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommAppointment]
     """


    return sync_detailed(
        client=client,
place=place,
external_id=external_id,
status=status,
start_date_time=start_date_time,
end_date_time=end_date_time,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    status: GetOpticommAppointmentsStatus | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Response[Error | list[OpticommAppointment]]:
    """ Find Appointments

     >**Required Scope(s):** data:read

    Lists your Opticomm appointments as the carrier's own `Appointment`
    documents. The answer is a bare array, newest first. We serve it from the
    documents we hold, so there is no call to the carrier. Filter by
    property (`place`), your reference (`externalId`), `status` (the
    carrier's vocabulary, such as RESERVED), or a slot-start window
    (`startDateTime` and `endDateTime`).

    Args:
        place (str | Unset):
        external_id (str | Unset):
        status (GetOpticommAppointmentsStatus | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | list[OpticommAppointment]]
     """


    kwargs = _get_kwargs(
        place=place,
external_id=external_id,
status=status,
start_date_time=start_date_time,
end_date_time=end_date_time,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    place: str | Unset = UNSET,
    external_id: str | Unset = UNSET,
    status: GetOpticommAppointmentsStatus | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Error | list[OpticommAppointment] | None:
    """ Find Appointments

     >**Required Scope(s):** data:read

    Lists your Opticomm appointments as the carrier's own `Appointment`
    documents. The answer is a bare array, newest first. We serve it from the
    documents we hold, so there is no call to the carrier. Filter by
    property (`place`), your reference (`externalId`), `status` (the
    carrier's vocabulary, such as RESERVED), or a slot-start window
    (`startDateTime` and `endDateTime`).

    Args:
        place (str | Unset):
        external_id (str | Unset):
        status (GetOpticommAppointmentsStatus | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | list[OpticommAppointment]
     """


    return (await asyncio_detailed(
        client=client,
place=place,
external_id=external_id,
status=status,
start_date_time=start_date_time,
end_date_time=end_date_time,

    )).parsed
