from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_opticomm_appointment_body_appointment_slot_appointment_slot_type import check_patch_opticomm_appointment_body_appointment_slot_appointment_slot_type
from ..models.patch_opticomm_appointment_body_appointment_slot_appointment_slot_type import PatchOpticommAppointmentBodyAppointmentSlotAppointmentSlotType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.patch_opticomm_appointment_body_appointment_slot_valid_for import PatchOpticommAppointmentBodyAppointmentSlotValidFor





T = TypeVar("T", bound="PatchOpticommAppointmentBodyAppointmentSlot")



@_attrs_define
class PatchOpticommAppointmentBodyAppointmentSlot:
    """ 
        Attributes:
            valid_for (PatchOpticommAppointmentBodyAppointmentSlotValidFor):
            appointment_slot_type (PatchOpticommAppointmentBodyAppointmentSlotAppointmentSlotType | Unset):
     """

    valid_for: PatchOpticommAppointmentBodyAppointmentSlotValidFor
    appointment_slot_type: PatchOpticommAppointmentBodyAppointmentSlotAppointmentSlotType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.patch_opticomm_appointment_body_appointment_slot_valid_for import PatchOpticommAppointmentBodyAppointmentSlotValidFor # noqa: PLC0415
        valid_for = self.valid_for.to_dict()

        appointment_slot_type: str | Unset = UNSET
        if not isinstance(self.appointment_slot_type, Unset):
            appointment_slot_type = self.appointment_slot_type



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "validFor": valid_for,
        })
        if appointment_slot_type is not UNSET:
            field_dict["appointmentSlotType"] = appointment_slot_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.patch_opticomm_appointment_body_appointment_slot_valid_for import PatchOpticommAppointmentBodyAppointmentSlotValidFor # noqa: PLC0415
        d = dict(src_dict)
        valid_for = PatchOpticommAppointmentBodyAppointmentSlotValidFor.from_dict(d.pop("validFor"))




        _appointment_slot_type = d.pop("appointmentSlotType", UNSET)
        appointment_slot_type: PatchOpticommAppointmentBodyAppointmentSlotAppointmentSlotType | Unset
        if isinstance(_appointment_slot_type,  Unset):
            appointment_slot_type = UNSET
        else:
            appointment_slot_type = check_patch_opticomm_appointment_body_appointment_slot_appointment_slot_type(_appointment_slot_type)




        patch_opticomm_appointment_body_appointment_slot = cls(
            valid_for=valid_for,
            appointment_slot_type=appointment_slot_type,
        )


        patch_opticomm_appointment_body_appointment_slot.additional_properties = d
        return patch_opticomm_appointment_body_appointment_slot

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
