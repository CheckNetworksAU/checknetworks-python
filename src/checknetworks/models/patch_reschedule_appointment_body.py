from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_reschedule_appointment_body_appointment_slot_type import check_patch_reschedule_appointment_body_appointment_slot_type
from ..models.patch_reschedule_appointment_body_appointment_slot_type import PatchRescheduleAppointmentBodyAppointmentSlotType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PatchRescheduleAppointmentBody")



@_attrs_define
class PatchRescheduleAppointmentBody:
    """ 
        Attributes:
            appointment_slot_type (PatchRescheduleAppointmentBodyAppointmentSlotType): Type of Appointment Time Slot.
                "AM" (morning), "PM" (afternoon), "AHA" (after hours), "CA" (customer appointment)
                After Hours Appointment (AHA) windows are:
                 • 5pm - 9pm (Monday to Friday)
                 • 8am - 12pm (Saturday & Sunday)
                 • 1pm - 5pm (Saturday & Sunday)
                AHA will apply to the following demand types:
                 • Standard Installation
                 • Non-Standard Installation
            start_date_time (datetime.datetime): Set the start time of the new timeslot.
                Must be a future time, but only up to 90 days.
                Use /appointments/query/reschedule to find available slots.
                Example: "2020-07-27T06:52:52+10:00"
            end_date_time (datetime.datetime | Unset): (Optional) Set the end time of the new timeslot.
                Must be a future time but only up to 90 days, and must be after the `startDateTime`.
                Use /appointments/query/reschedule to find available slots.
                Example: "2020-07-27T06:52:52+10:00"
     """

    appointment_slot_type: PatchRescheduleAppointmentBodyAppointmentSlotType
    start_date_time: datetime.datetime
    end_date_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        appointment_slot_type: str = self.appointment_slot_type

        start_date_time = self.start_date_time.isoformat()

        end_date_time: str | Unset = UNSET
        if not isinstance(self.end_date_time, Unset):
            end_date_time = self.end_date_time.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "appointmentSlotType": appointment_slot_type,
            "startDateTime": start_date_time,
        })
        if end_date_time is not UNSET:
            field_dict["endDateTime"] = end_date_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        appointment_slot_type = check_patch_reschedule_appointment_body_appointment_slot_type(d.pop("appointmentSlotType"))




        start_date_time = datetime.datetime.fromisoformat(d.pop("startDateTime"))




        _end_date_time = d.pop("endDateTime", UNSET)
        end_date_time: datetime.datetime | Unset
        if isinstance(_end_date_time,  Unset):
            end_date_time = UNSET
        else:
            end_date_time = datetime.datetime.fromisoformat(_end_date_time)




        patch_reschedule_appointment_body = cls(
            appointment_slot_type=appointment_slot_type,
            start_date_time=start_date_time,
            end_date_time=end_date_time,
        )


        patch_reschedule_appointment_body.additional_properties = d
        return patch_reschedule_appointment_body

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
