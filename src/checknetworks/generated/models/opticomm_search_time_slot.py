from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_search_appointment_slot import OpticommSearchAppointmentSlot
  from ..models.opticomm_search_time_slot_appointment import OpticommSearchTimeSlotAppointment
  from ..models.opticomm_search_time_slot_place import OpticommSearchTimeSlotPlace
  from ..models.opticomm_work_zone import OpticommWorkZone





T = TypeVar("T", bound="OpticommSearchTimeSlot")



@_attrs_define
class OpticommSearchTimeSlot:
    """ One upstream npis-appointments `SearchTimeSlot` — the availability answer for a property and window, with `workZone`
    and `place` kept as the carrier sends them and hrefs pointed at this API's own resources.

        Attributes:
            search_date (str | Unset):
            demand_type (str | Unset):  Example: Standard Install.
            appointment_type (str | Unset):  Example: Appointment.
            appointment_sla (str | Unset):  Example: Standard.
            priority_assist (str | Unset):  Example: No.
            end_user_type (str | Unset):  Example: Residential.
            place (OpticommSearchTimeSlotPlace | Unset):
            available_time_slot (list[OpticommSearchAppointmentSlot] | Unset):
            requested_time_slot (OpticommSearchAppointmentSlot | Unset): One offered technician slot.
            appointment (OpticommSearchTimeSlotAppointment | Unset): Present on a reschedule search.
            work_zone (OpticommWorkZone | Unset): The carrier's work-zone (community) context for a property, as upstream
                sends it.
     """

    search_date: str | Unset = UNSET
    demand_type: str | Unset = UNSET
    appointment_type: str | Unset = UNSET
    appointment_sla: str | Unset = UNSET
    priority_assist: str | Unset = UNSET
    end_user_type: str | Unset = UNSET
    place: OpticommSearchTimeSlotPlace | Unset = UNSET
    available_time_slot: list[OpticommSearchAppointmentSlot] | Unset = UNSET
    requested_time_slot: OpticommSearchAppointmentSlot | Unset = UNSET
    appointment: OpticommSearchTimeSlotAppointment | Unset = UNSET
    work_zone: OpticommWorkZone | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_search_appointment_slot import OpticommSearchAppointmentSlot # noqa: PLC0415
        from ..models.opticomm_search_time_slot_appointment import OpticommSearchTimeSlotAppointment # noqa: PLC0415
        from ..models.opticomm_search_time_slot_place import OpticommSearchTimeSlotPlace # noqa: PLC0415
        from ..models.opticomm_work_zone import OpticommWorkZone # noqa: PLC0415
        search_date = self.search_date

        demand_type = self.demand_type

        appointment_type = self.appointment_type

        appointment_sla = self.appointment_sla

        priority_assist = self.priority_assist

        end_user_type = self.end_user_type

        place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.place, Unset):
            place = self.place.to_dict()

        available_time_slot: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.available_time_slot, Unset):
            available_time_slot = []
            for available_time_slot_item_data in self.available_time_slot:
                available_time_slot_item = available_time_slot_item_data.to_dict()
                available_time_slot.append(available_time_slot_item)



        requested_time_slot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.requested_time_slot, Unset):
            requested_time_slot = self.requested_time_slot.to_dict()

        appointment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment, Unset):
            appointment = self.appointment.to_dict()

        work_zone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.work_zone, Unset):
            work_zone = self.work_zone.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if search_date is not UNSET:
            field_dict["searchDate"] = search_date
        if demand_type is not UNSET:
            field_dict["demandType"] = demand_type
        if appointment_type is not UNSET:
            field_dict["appointmentType"] = appointment_type
        if appointment_sla is not UNSET:
            field_dict["appointmentSLA"] = appointment_sla
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if place is not UNSET:
            field_dict["place"] = place
        if available_time_slot is not UNSET:
            field_dict["availableTimeSlot"] = available_time_slot
        if requested_time_slot is not UNSET:
            field_dict["requestedTimeSlot"] = requested_time_slot
        if appointment is not UNSET:
            field_dict["appointment"] = appointment
        if work_zone is not UNSET:
            field_dict["workZone"] = work_zone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_search_appointment_slot import OpticommSearchAppointmentSlot # noqa: PLC0415
        from ..models.opticomm_search_time_slot_appointment import OpticommSearchTimeSlotAppointment # noqa: PLC0415
        from ..models.opticomm_search_time_slot_place import OpticommSearchTimeSlotPlace # noqa: PLC0415
        from ..models.opticomm_work_zone import OpticommWorkZone # noqa: PLC0415
        d = dict(src_dict)
        search_date = d.pop("searchDate", UNSET)

        demand_type = d.pop("demandType", UNSET)

        appointment_type = d.pop("appointmentType", UNSET)

        appointment_sla = d.pop("appointmentSLA", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        end_user_type = d.pop("endUserType", UNSET)

        _place = d.pop("place", UNSET)
        place: OpticommSearchTimeSlotPlace | Unset
        if isinstance(_place,  Unset):
            place = UNSET
        else:
            place = OpticommSearchTimeSlotPlace.from_dict(_place)




        _available_time_slot = d.pop("availableTimeSlot", UNSET)
        available_time_slot: list[OpticommSearchAppointmentSlot] | Unset = UNSET
        if _available_time_slot is not UNSET:
            available_time_slot = []
            for available_time_slot_item_data in _available_time_slot:
                available_time_slot_item = OpticommSearchAppointmentSlot.from_dict(available_time_slot_item_data)



                available_time_slot.append(available_time_slot_item)


        _requested_time_slot = d.pop("requestedTimeSlot", UNSET)
        requested_time_slot: OpticommSearchAppointmentSlot | Unset
        if isinstance(_requested_time_slot,  Unset):
            requested_time_slot = UNSET
        else:
            requested_time_slot = OpticommSearchAppointmentSlot.from_dict(_requested_time_slot)




        _appointment = d.pop("appointment", UNSET)
        appointment: OpticommSearchTimeSlotAppointment | Unset
        if isinstance(_appointment,  Unset):
            appointment = UNSET
        else:
            appointment = OpticommSearchTimeSlotAppointment.from_dict(_appointment)




        _work_zone = d.pop("workZone", UNSET)
        work_zone: OpticommWorkZone | Unset
        if isinstance(_work_zone,  Unset):
            work_zone = UNSET
        else:
            work_zone = OpticommWorkZone.from_dict(_work_zone)




        opticomm_search_time_slot = cls(
            search_date=search_date,
            demand_type=demand_type,
            appointment_type=appointment_type,
            appointment_sla=appointment_sla,
            priority_assist=priority_assist,
            end_user_type=end_user_type,
            place=place,
            available_time_slot=available_time_slot,
            requested_time_slot=requested_time_slot,
            appointment=appointment,
            work_zone=work_zone,
        )


        opticomm_search_time_slot.additional_properties = d
        return opticomm_search_time_slot

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
