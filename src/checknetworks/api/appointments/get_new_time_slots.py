from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_new_time_slots_alternative_technology import check_get_new_time_slots_alternative_technology
from ...models.get_new_time_slots_alternative_technology import GetNewTimeSlotsAlternativeTechnology
from ...models.get_new_time_slots_appointment_sla import check_get_new_time_slots_appointment_sla
from ...models.get_new_time_slots_appointment_sla import GetNewTimeSlotsAppointmentSLA
from ...models.get_new_time_slots_appointment_slot_type import check_get_new_time_slots_appointment_slot_type
from ...models.get_new_time_slots_appointment_slot_type import GetNewTimeSlotsAppointmentSlotType
from ...models.get_new_time_slots_demand_type import check_get_new_time_slots_demand_type
from ...models.get_new_time_slots_demand_type import GetNewTimeSlotsDemandType
from ...models.get_new_time_slots_response_200 import GetNewTimeSlotsResponse200
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    loc_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,
    demand_type: GetNewTimeSlotsDemandType,
    appointment_sla: GetNewTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetNewTimeSlotsAppointmentSlotType | Unset = UNSET,
    priority_assist: bool | Unset = False,
    end_user: str | Unset = UNSET,
    alternative_technology: GetNewTimeSlotsAlternativeTechnology | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["locId"] = loc_id

    json_start_date_time = start_date_time.isoformat()
    params["startDateTime"] = json_start_date_time

    json_end_date_time: str | Unset = UNSET
    if not isinstance(end_date_time, Unset):
        json_end_date_time = end_date_time.isoformat()
    params["endDateTime"] = json_end_date_time

    json_demand_type: str = demand_type
    params["demandType"] = json_demand_type

    json_appointment_sla: str | Unset = UNSET
    if not isinstance(appointment_sla, Unset):
        json_appointment_sla = appointment_sla

    params["appointmentSLA"] = json_appointment_sla

    json_appointment_slot_type: str | Unset = UNSET
    if not isinstance(appointment_slot_type, Unset):
        json_appointment_slot_type = appointment_slot_type

    params["appointmentSlotType"] = json_appointment_slot_type

    params["priorityAssist"] = priority_assist

    params["endUser"] = end_user

    json_alternative_technology: str | Unset = UNSET
    if not isinstance(alternative_technology, Unset):
        json_alternative_technology = alternative_technology

    params["alternativeTechnology"] = json_alternative_technology


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/nbn/appointments/query/new",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | GetNewTimeSlotsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetNewTimeSlotsResponse200.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | GetNewTimeSlotsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,
    demand_type: GetNewTimeSlotsDemandType,
    appointment_sla: GetNewTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetNewTimeSlotsAppointmentSlotType | Unset = UNSET,
    priority_assist: bool | Unset = False,
    end_user: str | Unset = UNSET,
    alternative_technology: GetNewTimeSlotsAlternativeTechnology | Unset = UNSET,

) -> Response[Error | GetNewTimeSlotsResponse200]:
    """ Find timeslots for making a new Appointment

     >**Required Scope(s):** data:read

    Lists the timeslots available for a new appointment.

    Args:
        loc_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):
        demand_type (GetNewTimeSlotsDemandType):
        appointment_sla (GetNewTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetNewTimeSlotsAppointmentSlotType | Unset):
        priority_assist (bool | Unset):  Default: False.
        end_user (str | Unset):
        alternative_technology (GetNewTimeSlotsAlternativeTechnology | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetNewTimeSlotsResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
start_date_time=start_date_time,
end_date_time=end_date_time,
demand_type=demand_type,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
priority_assist=priority_assist,
end_user=end_user,
alternative_technology=alternative_technology,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,
    demand_type: GetNewTimeSlotsDemandType,
    appointment_sla: GetNewTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetNewTimeSlotsAppointmentSlotType | Unset = UNSET,
    priority_assist: bool | Unset = False,
    end_user: str | Unset = UNSET,
    alternative_technology: GetNewTimeSlotsAlternativeTechnology | Unset = UNSET,

) -> Error | GetNewTimeSlotsResponse200 | None:
    """ Find timeslots for making a new Appointment

     >**Required Scope(s):** data:read

    Lists the timeslots available for a new appointment.

    Args:
        loc_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):
        demand_type (GetNewTimeSlotsDemandType):
        appointment_sla (GetNewTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetNewTimeSlotsAppointmentSlotType | Unset):
        priority_assist (bool | Unset):  Default: False.
        end_user (str | Unset):
        alternative_technology (GetNewTimeSlotsAlternativeTechnology | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetNewTimeSlotsResponse200
     """


    return sync_detailed(
        client=client,
loc_id=loc_id,
start_date_time=start_date_time,
end_date_time=end_date_time,
demand_type=demand_type,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
priority_assist=priority_assist,
end_user=end_user,
alternative_technology=alternative_technology,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,
    demand_type: GetNewTimeSlotsDemandType,
    appointment_sla: GetNewTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetNewTimeSlotsAppointmentSlotType | Unset = UNSET,
    priority_assist: bool | Unset = False,
    end_user: str | Unset = UNSET,
    alternative_technology: GetNewTimeSlotsAlternativeTechnology | Unset = UNSET,

) -> Response[Error | GetNewTimeSlotsResponse200]:
    """ Find timeslots for making a new Appointment

     >**Required Scope(s):** data:read

    Lists the timeslots available for a new appointment.

    Args:
        loc_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):
        demand_type (GetNewTimeSlotsDemandType):
        appointment_sla (GetNewTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetNewTimeSlotsAppointmentSlotType | Unset):
        priority_assist (bool | Unset):  Default: False.
        end_user (str | Unset):
        alternative_technology (GetNewTimeSlotsAlternativeTechnology | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetNewTimeSlotsResponse200]
     """


    kwargs = _get_kwargs(
        loc_id=loc_id,
start_date_time=start_date_time,
end_date_time=end_date_time,
demand_type=demand_type,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
priority_assist=priority_assist,
end_user=end_user,
alternative_technology=alternative_technology,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    loc_id: str,
    start_date_time: datetime.datetime,
    end_date_time: datetime.datetime | Unset = UNSET,
    demand_type: GetNewTimeSlotsDemandType,
    appointment_sla: GetNewTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetNewTimeSlotsAppointmentSlotType | Unset = UNSET,
    priority_assist: bool | Unset = False,
    end_user: str | Unset = UNSET,
    alternative_technology: GetNewTimeSlotsAlternativeTechnology | Unset = UNSET,

) -> Error | GetNewTimeSlotsResponse200 | None:
    """ Find timeslots for making a new Appointment

     >**Required Scope(s):** data:read

    Lists the timeslots available for a new appointment.

    Args:
        loc_id (str):
        start_date_time (datetime.datetime):
        end_date_time (datetime.datetime | Unset):
        demand_type (GetNewTimeSlotsDemandType):
        appointment_sla (GetNewTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetNewTimeSlotsAppointmentSlotType | Unset):
        priority_assist (bool | Unset):  Default: False.
        end_user (str | Unset):
        alternative_technology (GetNewTimeSlotsAlternativeTechnology | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetNewTimeSlotsResponse200
     """


    return (await asyncio_detailed(
        client=client,
loc_id=loc_id,
start_date_time=start_date_time,
end_date_time=end_date_time,
demand_type=demand_type,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
priority_assist=priority_assist,
end_user=end_user,
alternative_technology=alternative_technology,

    )).parsed
