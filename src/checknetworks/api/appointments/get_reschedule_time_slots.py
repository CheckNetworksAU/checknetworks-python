from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_reschedule_time_slots_response_200 import GetRescheduleTimeSlotsResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    appointment_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["appointmentId"] = appointment_id

    json_start_date_time = start_date_time.isoformat()
    params["startDateTime"] = json_start_date_time

    json_end_date_time: str | Unset = UNSET
    if not isinstance(end_date_time, Unset):
        json_end_date_time = end_date_time.isoformat()
    params["endDateTime"] = json_end_date_time


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/appointments/query/reschedule",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetRescheduleTimeSlotsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetRescheduleTimeSlotsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetRescheduleTimeSlotsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    appointment_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Response[Error | GetRescheduleTimeSlotsResponse200]:
    """ Find timeslots for rescheduling an Appointment

     >**Required Scope(s):** data:read

    Args:
        appointment_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRescheduleTimeSlotsResponse200]
     """


    kwargs = _get_kwargs(
        appointment_id=appointment_id,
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
    appointment_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Error | GetRescheduleTimeSlotsResponse200 | None:
    """ Find timeslots for rescheduling an Appointment

     >**Required Scope(s):** data:read

    Args:
        appointment_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRescheduleTimeSlotsResponse200
     """


    return sync_detailed(
        client=client,
appointment_id=appointment_id,
start_date_time=start_date_time,
end_date_time=end_date_time,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    appointment_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Response[Error | GetRescheduleTimeSlotsResponse200]:
    """ Find timeslots for rescheduling an Appointment

     >**Required Scope(s):** data:read

    Args:
        appointment_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetRescheduleTimeSlotsResponse200]
     """


    kwargs = _get_kwargs(
        appointment_id=appointment_id,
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
    appointment_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,

) -> Error | GetRescheduleTimeSlotsResponse200 | None:
    """ Find timeslots for rescheduling an Appointment

     >**Required Scope(s):** data:read

    Args:
        appointment_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetRescheduleTimeSlotsResponse200
     """


    return (await asyncio_detailed(
        client=client,
appointment_id=appointment_id,
start_date_time=start_date_time,
end_date_time=end_date_time,

    )).parsed
