from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.time_slot_appointment_slot_type import check_time_slot_appointment_slot_type
from ..models.time_slot_appointment_slot_type import TimeSlotAppointmentSlotType
from ..models.time_slot_within_time_window import check_time_slot_within_time_window
from ..models.time_slot_within_time_window import TimeSlotWithinTimeWindow
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.time_period import TimePeriod





T = TypeVar("T", bound="TimeSlot")



@_attrs_define
class TimeSlot:
    """ 
        Attributes:
            valid_for (TimePeriod | Unset):
            appointment_slot_type (TimeSlotAppointmentSlotType | Unset): Appointment Slot Type.
                - AM - Morning
                - PM - Afternoon
                - AHA - After-Hours Appointment
                - CA - Customer Appointment
                 Example: AM.
            within_time_window (TimeSlotWithinTimeWindow | Unset): Is the timeslot is within the Order/Incident SLA period?.
                Only reliable for FTTN, FTTB, and Satellite technologies with Demand Types other than 'Service Restoration'.
                Otherwise, this information is deprecated and should be ignored. Example: true.
     """

    valid_for: TimePeriod | Unset = UNSET
    appointment_slot_type: TimeSlotAppointmentSlotType | Unset = UNSET
    within_time_window: TimeSlotWithinTimeWindow | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.time_period import TimePeriod # noqa: PLC0415
        valid_for: dict[str, Any] | Unset = UNSET
        if not isinstance(self.valid_for, Unset):
            valid_for = self.valid_for.to_dict()

        appointment_slot_type: str | Unset = UNSET
        if not isinstance(self.appointment_slot_type, Unset):
            appointment_slot_type = self.appointment_slot_type


        within_time_window: str | Unset = UNSET
        if not isinstance(self.within_time_window, Unset):
            within_time_window = self.within_time_window



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if valid_for is not UNSET:
            field_dict["validFor"] = valid_for
        if appointment_slot_type is not UNSET:
            field_dict["appointmentSlotType"] = appointment_slot_type
        if within_time_window is not UNSET:
            field_dict["withinTimeWindow"] = within_time_window

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.time_period import TimePeriod # noqa: PLC0415
        d = dict(src_dict)
        _valid_for = d.pop("validFor", UNSET)
        valid_for: TimePeriod | Unset
        if isinstance(_valid_for,  Unset):
            valid_for = UNSET
        else:
            valid_for = TimePeriod.from_dict(_valid_for)




        _appointment_slot_type = d.pop("appointmentSlotType", UNSET)
        appointment_slot_type: TimeSlotAppointmentSlotType | Unset
        if isinstance(_appointment_slot_type,  Unset):
            appointment_slot_type = UNSET
        else:
            appointment_slot_type = check_time_slot_appointment_slot_type(_appointment_slot_type)




        _within_time_window = d.pop("withinTimeWindow", UNSET)
        within_time_window: TimeSlotWithinTimeWindow | Unset
        if isinstance(_within_time_window,  Unset):
            within_time_window = UNSET
        else:
            within_time_window = check_time_slot_within_time_window(_within_time_window)




        time_slot = cls(
            valid_for=valid_for,
            appointment_slot_type=appointment_slot_type,
            within_time_window=within_time_window,
        )


        time_slot.additional_properties = d
        return time_slot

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
