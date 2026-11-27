from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="PatchOpticommAppointmentBodyAppointmentSlotValidFor")



@_attrs_define
class PatchOpticommAppointmentBodyAppointmentSlotValidFor:
    """ 
        Attributes:
            start_date_time (datetime.datetime):
            end_date_time (datetime.datetime): Must be after `startDateTime`.
     """

    start_date_time: datetime.datetime
    end_date_time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start_date_time = self.start_date_time.isoformat()

        end_date_time = self.end_date_time.isoformat()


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
        start_date_time = datetime.datetime.fromisoformat(d.pop("startDateTime"))




        end_date_time = datetime.datetime.fromisoformat(d.pop("endDateTime"))




        patch_opticomm_appointment_body_appointment_slot_valid_for = cls(
            start_date_time=start_date_time,
            end_date_time=end_date_time,
        )


        patch_opticomm_appointment_body_appointment_slot_valid_for.additional_properties = d
        return patch_opticomm_appointment_body_appointment_slot_valid_for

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
