from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor")



@_attrs_define
class OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor:
    """ 
        Attributes:
            start_date_time (str | Unset):
            end_date_time (str | Unset):
     """

    start_date_time: str | Unset = UNSET
    end_date_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        start_date_time = self.start_date_time

        end_date_time = self.end_date_time


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if start_date_time is not UNSET:
            field_dict["startDateTime"] = start_date_time
        if end_date_time is not UNSET:
            field_dict["endDateTime"] = end_date_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start_date_time = d.pop("startDateTime", UNSET)

        end_date_time = d.pop("endDateTime", UNSET)

        opticomm_appointment_appointment_history_item_appointment_slot_history_valid_for = cls(
            start_date_time=start_date_time,
            end_date_time=end_date_time,
        )


        opticomm_appointment_appointment_history_item_appointment_slot_history_valid_for.additional_properties = d
        return opticomm_appointment_appointment_history_item_appointment_slot_history_valid_for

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
