from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.available_time_slot_appointment_lead_time import AvailableTimeSlotAppointmentLeadTime
from ..models.available_time_slot_appointment_lead_time import check_available_time_slot_appointment_lead_time
from ..models.available_time_slot_appointment_slot_type import AvailableTimeSlotAppointmentSlotType
from ..models.available_time_slot_appointment_slot_type import check_available_time_slot_appointment_slot_type
from ..models.available_time_slot_within_time_window import AvailableTimeSlotWithinTimeWindow
from ..models.available_time_slot_within_time_window import check_available_time_slot_within_time_window
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.time_period import TimePeriod





T = TypeVar("T", bound="AvailableTimeSlot")



@_attrs_define
class AvailableTimeSlot:
    """ 
        Attributes:
            appointment_slot_type (AvailableTimeSlotAppointmentSlotType | Unset): Appointment Slot Type.
                - AM - Morning
                - PM - Afternoon
                - AHA - After-Hours Appointment
                - CA - Customer Appointment
                 Example: AM.
            valid_for (TimePeriod | Unset):
            within_time_window (AvailableTimeSlotWithinTimeWindow | Unset): Is the timeslot is within the Order/Incident SLA
                period?.
                Only reliable for FTTN, FTTB, and Satellite technologies with Demand Types other than 'Service Restoration'.
                Otherwise, this information is deprecated and should be ignored. Example: true.
            appointment_lead_time (AvailableTimeSlotAppointmentLeadTime | Unset): Lead Time for the Time Slot listed as a
                result of looking for available slots Example: Standard.
     """

    appointment_slot_type: AvailableTimeSlotAppointmentSlotType | Unset = UNSET
    valid_for: TimePeriod | Unset = UNSET
    within_time_window: AvailableTimeSlotWithinTimeWindow | Unset = UNSET
    appointment_lead_time: AvailableTimeSlotAppointmentLeadTime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.time_period import TimePeriod # noqa: PLC0415
        appointment_slot_type: str | Unset = UNSET
        if not isinstance(self.appointment_slot_type, Unset):
            appointment_slot_type = self.appointment_slot_type


        valid_for: dict[str, Any] | Unset = UNSET
        if not isinstance(self.valid_for, Unset):
            valid_for = self.valid_for.to_dict()

        within_time_window: str | Unset = UNSET
        if not isinstance(self.within_time_window, Unset):
            within_time_window = self.within_time_window


        appointment_lead_time: str | Unset = UNSET
        if not isinstance(self.appointment_lead_time, Unset):
            appointment_lead_time = self.appointment_lead_time



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if appointment_slot_type is not UNSET:
            field_dict["appointmentSlotType"] = appointment_slot_type
        if valid_for is not UNSET:
            field_dict["validFor"] = valid_for
        if within_time_window is not UNSET:
            field_dict["withinTimeWindow"] = within_time_window
        if appointment_lead_time is not UNSET:
            field_dict["appointmentLeadTime"] = appointment_lead_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.time_period import TimePeriod # noqa: PLC0415
        d = dict(src_dict)
        _appointment_slot_type = d.pop("appointmentSlotType", UNSET)
        appointment_slot_type: AvailableTimeSlotAppointmentSlotType | Unset
        if isinstance(_appointment_slot_type,  Unset):
            appointment_slot_type = UNSET
        else:
            appointment_slot_type = check_available_time_slot_appointment_slot_type(_appointment_slot_type)




        _valid_for = d.pop("validFor", UNSET)
        valid_for: TimePeriod | Unset
        if isinstance(_valid_for,  Unset):
            valid_for = UNSET
        else:
            valid_for = TimePeriod.from_dict(_valid_for)




        _within_time_window = d.pop("withinTimeWindow", UNSET)
        within_time_window: AvailableTimeSlotWithinTimeWindow | Unset
        if isinstance(_within_time_window,  Unset):
            within_time_window = UNSET
        else:
            within_time_window = check_available_time_slot_within_time_window(_within_time_window)




        _appointment_lead_time = d.pop("appointmentLeadTime", UNSET)
        appointment_lead_time: AvailableTimeSlotAppointmentLeadTime | Unset
        if isinstance(_appointment_lead_time,  Unset):
            appointment_lead_time = UNSET
        else:
            appointment_lead_time = check_available_time_slot_appointment_lead_time(_appointment_lead_time)




        available_time_slot = cls(
            appointment_slot_type=appointment_slot_type,
            valid_for=valid_for,
            within_time_window=within_time_window,
            appointment_lead_time=appointment_lead_time,
        )


        available_time_slot.additional_properties = d
        return available_time_slot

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
