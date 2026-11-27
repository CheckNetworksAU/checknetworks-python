from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_appointment_appointment_history_item_appointment_slot_history_valid_for import OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor





T = TypeVar("T", bound="OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory")



@_attrs_define
class OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistory:
    """ 
        Attributes:
            appointment_slot_type (str | Unset):
            sunset_timer (str | Unset):
            valid_for (OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor | Unset):
     """

    appointment_slot_type: str | Unset = UNSET
    sunset_timer: str | Unset = UNSET
    valid_for: OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_appointment_appointment_history_item_appointment_slot_history_valid_for import OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor # noqa: PLC0415
        appointment_slot_type = self.appointment_slot_type

        sunset_timer = self.sunset_timer

        valid_for: dict[str, Any] | Unset = UNSET
        if not isinstance(self.valid_for, Unset):
            valid_for = self.valid_for.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if appointment_slot_type is not UNSET:
            field_dict["appointmentSlotType"] = appointment_slot_type
        if sunset_timer is not UNSET:
            field_dict["sunsetTimer"] = sunset_timer
        if valid_for is not UNSET:
            field_dict["validFor"] = valid_for

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_appointment_appointment_history_item_appointment_slot_history_valid_for import OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor # noqa: PLC0415
        d = dict(src_dict)
        appointment_slot_type = d.pop("appointmentSlotType", UNSET)

        sunset_timer = d.pop("sunsetTimer", UNSET)

        _valid_for = d.pop("validFor", UNSET)
        valid_for: OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor | Unset
        if isinstance(_valid_for,  Unset):
            valid_for = UNSET
        else:
            valid_for = OpticommAppointmentAppointmentHistoryItemAppointmentSlotHistoryValidFor.from_dict(_valid_for)




        opticomm_appointment_appointment_history_item_appointment_slot_history = cls(
            appointment_slot_type=appointment_slot_type,
            sunset_timer=sunset_timer,
            valid_for=valid_for,
        )


        opticomm_appointment_appointment_history_item_appointment_slot_history.additional_properties = d
        return opticomm_appointment_appointment_history_item_appointment_slot_history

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
