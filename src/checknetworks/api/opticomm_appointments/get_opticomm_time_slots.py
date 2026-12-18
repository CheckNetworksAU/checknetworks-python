from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.get_opticomm_time_slots_appointment_sla import check_get_opticomm_time_slots_appointment_sla
from ...models.get_opticomm_time_slots_appointment_sla import GetOpticommTimeSlotsAppointmentSLA
from ...models.get_opticomm_time_slots_appointment_slot_type import check_get_opticomm_time_slots_appointment_slot_type
from ...models.get_opticomm_time_slots_appointment_slot_type import GetOpticommTimeSlotsAppointmentSlotType
from ...models.get_opticomm_time_slots_appointment_type import check_get_opticomm_time_slots_appointment_type
from ...models.get_opticomm_time_slots_appointment_type import GetOpticommTimeSlotsAppointmentType
from ...models.get_opticomm_time_slots_demand_type import check_get_opticomm_time_slots_demand_type
from ...models.get_opticomm_time_slots_demand_type import GetOpticommTimeSlotsDemandType
from ...models.get_opticomm_time_slots_end_user_type import check_get_opticomm_time_slots_end_user_type
from ...models.get_opticomm_time_slots_end_user_type import GetOpticommTimeSlotsEndUserType
from ...models.get_opticomm_time_slots_priority_assist import check_get_opticomm_time_slots_priority_assist
from ...models.get_opticomm_time_slots_priority_assist import GetOpticommTimeSlotsPriorityAssist
from ...models.opticomm_carrier_error import OpticommCarrierError
from ...models.opticomm_search_time_slot import OpticommSearchTimeSlot
from ...types import UNSET, Unset
from typing import cast
import datetime



def _get_kwargs(
    *,
    property_id: str | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    demand_type: GetOpticommTimeSlotsDemandType,
    start_date_time: datetime.datetime | str,
    end_date_time: datetime.datetime | str,
    appointment_sla: GetOpticommTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetOpticommTimeSlotsAppointmentSlotType | Unset = UNSET,
    appointment_type: GetOpticommTimeSlotsAppointmentType | Unset = UNSET,
    end_user_type: GetOpticommTimeSlotsEndUserType | Unset = UNSET,
    priority_assist: GetOpticommTimeSlotsPriorityAssist | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["propertyId"] = property_id

    params["appointmentId"] = appointment_id

    json_demand_type: str = demand_type
    params["demandType"] = json_demand_type

    json_start_date_time: str
    if isinstance(start_date_time, datetime.datetime):
        json_start_date_time = start_date_time.isoformat()
    else:
        json_start_date_time = start_date_time
    params["startDateTime"] = json_start_date_time

    json_end_date_time: str
    if isinstance(end_date_time, datetime.datetime):
        json_end_date_time = end_date_time.isoformat()
    else:
        json_end_date_time = end_date_time
    params["endDateTime"] = json_end_date_time

    json_appointment_sla: str | Unset = UNSET
    if not isinstance(appointment_sla, Unset):
        json_appointment_sla = appointment_sla

    params["appointmentSLA"] = json_appointment_sla

    json_appointment_slot_type: str | Unset = UNSET
    if not isinstance(appointment_slot_type, Unset):
        json_appointment_slot_type = appointment_slot_type

    params["appointmentSlotType"] = json_appointment_slot_type

    json_appointment_type: str | Unset = UNSET
    if not isinstance(appointment_type, Unset):
        json_appointment_type = appointment_type

    params["appointmentType"] = json_appointment_type

    json_end_user_type: str | Unset = UNSET
    if not isinstance(end_user_type, Unset):
        json_end_user_type = end_user_type

    params["endUserType"] = json_end_user_type

    json_priority_assist: str | Unset = UNSET
    if not isinstance(priority_assist, Unset):
        json_priority_assist = priority_assist

    params["priorityAssist"] = json_priority_assist

    params["endUser"] = end_user


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/opticomm/timeSlots",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = OpticommSearchTimeSlot.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        def _parse_response_400(data: object) -> Error | OpticommCarrierError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = Error.from_dict(data)



                return response_400_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_400_type_1 = OpticommCarrierError.from_dict(data)



            return response_400_type_1

        response_400 = _parse_response_400(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    property_id: str | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    demand_type: GetOpticommTimeSlotsDemandType,
    start_date_time: datetime.datetime | str,
    end_date_time: datetime.datetime | str,
    appointment_sla: GetOpticommTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetOpticommTimeSlotsAppointmentSlotType | Unset = UNSET,
    appointment_type: GetOpticommTimeSlotsAppointmentType | Unset = UNSET,
    end_user_type: GetOpticommTimeSlotsEndUserType | Unset = UNSET,
    priority_assist: GetOpticommTimeSlotsPriorityAssist | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot]]:
    """ Find Available Time Slots

     >**Required Scope(s):** data:read

    Finds the available technician slots at a property within a window. We
    read them live from the carrier, and never cache them, because
    availability changes quickly. The answer is in the carrier's own
    `SearchTimeSlot` shape. Send `propertyId`, or send `appointmentId` to
    search around an existing appointment. We then use its property.
    `Service Restoration` and `Single Truck Roll` searches need you to hold
    a service at the property.

    Args:
        property_id (str | Unset):
        appointment_id (str | Unset):
        demand_type (GetOpticommTimeSlotsDemandType):
        start_date_time (datetime.datetime | str):
        end_date_time (datetime.datetime | str):
        appointment_sla (GetOpticommTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetOpticommTimeSlotsAppointmentSlotType | Unset):
        appointment_type (GetOpticommTimeSlotsAppointmentType | Unset):
        end_user_type (GetOpticommTimeSlotsEndUserType | Unset):
        priority_assist (GetOpticommTimeSlotsPriorityAssist | Unset):
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot]]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
appointment_id=appointment_id,
demand_type=demand_type,
start_date_time=start_date_time,
end_date_time=end_date_time,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
appointment_type=appointment_type,
end_user_type=end_user_type,
priority_assist=priority_assist,
end_user=end_user,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    property_id: str | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    demand_type: GetOpticommTimeSlotsDemandType,
    start_date_time: datetime.datetime | str,
    end_date_time: datetime.datetime | str,
    appointment_sla: GetOpticommTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetOpticommTimeSlotsAppointmentSlotType | Unset = UNSET,
    appointment_type: GetOpticommTimeSlotsAppointmentType | Unset = UNSET,
    end_user_type: GetOpticommTimeSlotsEndUserType | Unset = UNSET,
    priority_assist: GetOpticommTimeSlotsPriorityAssist | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot] | None:
    """ Find Available Time Slots

     >**Required Scope(s):** data:read

    Finds the available technician slots at a property within a window. We
    read them live from the carrier, and never cache them, because
    availability changes quickly. The answer is in the carrier's own
    `SearchTimeSlot` shape. Send `propertyId`, or send `appointmentId` to
    search around an existing appointment. We then use its property.
    `Service Restoration` and `Single Truck Roll` searches need you to hold
    a service at the property.

    Args:
        property_id (str | Unset):
        appointment_id (str | Unset):
        demand_type (GetOpticommTimeSlotsDemandType):
        start_date_time (datetime.datetime | str):
        end_date_time (datetime.datetime | str):
        appointment_sla (GetOpticommTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetOpticommTimeSlotsAppointmentSlotType | Unset):
        appointment_type (GetOpticommTimeSlotsAppointmentType | Unset):
        end_user_type (GetOpticommTimeSlotsEndUserType | Unset):
        priority_assist (GetOpticommTimeSlotsPriorityAssist | Unset):
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot]
     """


    return sync_detailed(
        client=client,
property_id=property_id,
appointment_id=appointment_id,
demand_type=demand_type,
start_date_time=start_date_time,
end_date_time=end_date_time,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
appointment_type=appointment_type,
end_user_type=end_user_type,
priority_assist=priority_assist,
end_user=end_user,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    property_id: str | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    demand_type: GetOpticommTimeSlotsDemandType,
    start_date_time: datetime.datetime | str,
    end_date_time: datetime.datetime | str,
    appointment_sla: GetOpticommTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetOpticommTimeSlotsAppointmentSlotType | Unset = UNSET,
    appointment_type: GetOpticommTimeSlotsAppointmentType | Unset = UNSET,
    end_user_type: GetOpticommTimeSlotsEndUserType | Unset = UNSET,
    priority_assist: GetOpticommTimeSlotsPriorityAssist | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Response[Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot]]:
    """ Find Available Time Slots

     >**Required Scope(s):** data:read

    Finds the available technician slots at a property within a window. We
    read them live from the carrier, and never cache them, because
    availability changes quickly. The answer is in the carrier's own
    `SearchTimeSlot` shape. Send `propertyId`, or send `appointmentId` to
    search around an existing appointment. We then use its property.
    `Service Restoration` and `Single Truck Roll` searches need you to hold
    a service at the property.

    Args:
        property_id (str | Unset):
        appointment_id (str | Unset):
        demand_type (GetOpticommTimeSlotsDemandType):
        start_date_time (datetime.datetime | str):
        end_date_time (datetime.datetime | str):
        appointment_sla (GetOpticommTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetOpticommTimeSlotsAppointmentSlotType | Unset):
        appointment_type (GetOpticommTimeSlotsAppointmentType | Unset):
        end_user_type (GetOpticommTimeSlotsEndUserType | Unset):
        priority_assist (GetOpticommTimeSlotsPriorityAssist | Unset):
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot]]
     """


    kwargs = _get_kwargs(
        property_id=property_id,
appointment_id=appointment_id,
demand_type=demand_type,
start_date_time=start_date_time,
end_date_time=end_date_time,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
appointment_type=appointment_type,
end_user_type=end_user_type,
priority_assist=priority_assist,
end_user=end_user,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    property_id: str | Unset = UNSET,
    appointment_id: str | Unset = UNSET,
    demand_type: GetOpticommTimeSlotsDemandType,
    start_date_time: datetime.datetime | str,
    end_date_time: datetime.datetime | str,
    appointment_sla: GetOpticommTimeSlotsAppointmentSLA | Unset = UNSET,
    appointment_slot_type: GetOpticommTimeSlotsAppointmentSlotType | Unset = UNSET,
    appointment_type: GetOpticommTimeSlotsAppointmentType | Unset = UNSET,
    end_user_type: GetOpticommTimeSlotsEndUserType | Unset = UNSET,
    priority_assist: GetOpticommTimeSlotsPriorityAssist | Unset = UNSET,
    end_user: str | Unset = UNSET,

) -> Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot] | None:
    """ Find Available Time Slots

     >**Required Scope(s):** data:read

    Finds the available technician slots at a property within a window. We
    read them live from the carrier, and never cache them, because
    availability changes quickly. The answer is in the carrier's own
    `SearchTimeSlot` shape. Send `propertyId`, or send `appointmentId` to
    search around an existing appointment. We then use its property.
    `Service Restoration` and `Single Truck Roll` searches need you to hold
    a service at the property.

    Args:
        property_id (str | Unset):
        appointment_id (str | Unset):
        demand_type (GetOpticommTimeSlotsDemandType):
        start_date_time (datetime.datetime | str):
        end_date_time (datetime.datetime | str):
        appointment_sla (GetOpticommTimeSlotsAppointmentSLA | Unset):
        appointment_slot_type (GetOpticommTimeSlotsAppointmentSlotType | Unset):
        appointment_type (GetOpticommTimeSlotsAppointmentType | Unset):
        end_user_type (GetOpticommTimeSlotsEndUserType | Unset):
        priority_assist (GetOpticommTimeSlotsPriorityAssist | Unset):
        end_user (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Error | OpticommCarrierError | list[OpticommSearchTimeSlot]
     """


    return (await asyncio_detailed(
        client=client,
property_id=property_id,
appointment_id=appointment_id,
demand_type=demand_type,
start_date_time=start_date_time,
end_date_time=end_date_time,
appointment_sla=appointment_sla,
appointment_slot_type=appointment_slot_type,
appointment_type=appointment_type,
end_user_type=end_user_type,
priority_assist=priority_assist,
end_user=end_user,

    )).parsed
