from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_search_appointment_slot_valid_for import OpticommSearchAppointmentSlotValidFor





T = TypeVar("T", bound="OpticommSearchAppointmentSlot")



@_attrs_define
class OpticommSearchAppointmentSlot:
    """ One offered technician slot.

        Attributes:
            appointment_slot_type (str | Unset):  Example: AM.
            appointment_lead_time (str | Unset):
            valid_for (OpticommSearchAppointmentSlotValidFor | Unset):
            within_time_window (bool | Unset):
     """

    appointment_slot_type: str | Unset = UNSET
    appointment_lead_time: str | Unset = UNSET
    valid_for: OpticommSearchAppointmentSlotValidFor | Unset = UNSET
    within_time_window: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_search_appointment_slot_valid_for import OpticommSearchAppointmentSlotValidFor # noqa: PLC0415
        appointment_slot_type = self.appointment_slot_type

        appointment_lead_time = self.appointment_lead_time

        valid_for: dict[str, Any] | Unset = UNSET
        if not isinstance(self.valid_for, Unset):
            valid_for = self.valid_for.to_dict()

        within_time_window = self.within_time_window


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if appointment_slot_type is not UNSET:
            field_dict["appointmentSlotType"] = appointment_slot_type
        if appointment_lead_time is not UNSET:
            field_dict["appointmentLeadTime"] = appointment_lead_time
        if valid_for is not UNSET:
            field_dict["validFor"] = valid_for
        if within_time_window is not UNSET:
            field_dict["withinTimeWindow"] = within_time_window

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_search_appointment_slot_valid_for import OpticommSearchAppointmentSlotValidFor # noqa: PLC0415
        d = dict(src_dict)
        appointment_slot_type = d.pop("appointmentSlotType", UNSET)

        appointment_lead_time = d.pop("appointmentLeadTime", UNSET)

        _valid_for = d.pop("validFor", UNSET)
        valid_for: OpticommSearchAppointmentSlotValidFor | Unset
        if isinstance(_valid_for,  Unset):
            valid_for = UNSET
        else:
            valid_for = OpticommSearchAppointmentSlotValidFor.from_dict(_valid_for)




        within_time_window = d.pop("withinTimeWindow", UNSET)

        opticomm_search_appointment_slot = cls(
            appointment_slot_type=appointment_slot_type,
            appointment_lead_time=appointment_lead_time,
            valid_for=valid_for,
            within_time_window=within_time_window,
        )


        opticomm_search_appointment_slot.additional_properties = d
        return opticomm_search_appointment_slot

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
