from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="PostOpticommAppointmentsBodyAppointmentSlotValidFor")



@_attrs_define
class PostOpticommAppointmentsBodyAppointmentSlotValidFor:
    """ The slot as `GET /opticomm/timeSlots` returned it. It is a date-time with or without an offset, and we pass it to
    Opticomm as you give it.

        Attributes:
            start_date_time (datetime.datetime | str):
            end_date_time (datetime.datetime | str): Must be after `startDateTime`.
     """

    start_date_time: datetime.datetime | str
    end_date_time: datetime.datetime | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start_date_time: str
        if isinstance(self.start_date_time, datetime.datetime):
            start_date_time = self.start_date_time.isoformat()
        else:
            start_date_time = self.start_date_time

        end_date_time: str
        if isinstance(self.end_date_time, datetime.datetime):
            end_date_time = self.end_date_time.isoformat()
        else:
            end_date_time = self.end_date_time


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "startDateTime": start_date_time,
            "endDateTime": end_date_time,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_start_date_time(data: object) -> datetime.datetime | str:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_time_type_0 = datetime.datetime.fromisoformat(data)



                return start_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | str, data)

        start_date_time = _parse_start_date_time(d.pop("startDateTime"))


        def _parse_end_date_time(data: object) -> datetime.datetime | str:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_time_type_0 = datetime.datetime.fromisoformat(data)



                return end_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | str, data)

        end_date_time = _parse_end_date_time(d.pop("endDateTime"))


        post_opticomm_appointments_body_appointment_slot_valid_for = cls(
            start_date_time=start_date_time,
            end_date_time=end_date_time,
        )


        post_opticomm_appointments_body_appointment_slot_valid_for.additional_properties = d
        return post_opticomm_appointments_body_appointment_slot_valid_for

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
