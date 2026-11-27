from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_opticomm_appointments_body_appointment_slot_appointment_slot_type import check_post_opticomm_appointments_body_appointment_slot_appointment_slot_type
from ..models.post_opticomm_appointments_body_appointment_slot_appointment_slot_type import PostOpticommAppointmentsBodyAppointmentSlotAppointmentSlotType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_opticomm_appointments_body_appointment_slot_valid_for import PostOpticommAppointmentsBodyAppointmentSlotValidFor





T = TypeVar("T", bound="PostOpticommAppointmentsBodyAppointmentSlot")



@_attrs_define
class PostOpticommAppointmentsBodyAppointmentSlot:
    """ 
        Attributes:
            valid_for (PostOpticommAppointmentsBodyAppointmentSlotValidFor): The slot as `GET /opticomm/timeSlots` returned
                it. It is a date-time with or without an offset, and we pass it to Opticomm as you give it.
            appointment_slot_type (PostOpticommAppointmentsBodyAppointmentSlotAppointmentSlotType | Unset):
     """

    valid_for: PostOpticommAppointmentsBodyAppointmentSlotValidFor
    appointment_slot_type: PostOpticommAppointmentsBodyAppointmentSlotAppointmentSlotType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_opticomm_appointments_body_appointment_slot_valid_for import PostOpticommAppointmentsBodyAppointmentSlotValidFor # noqa: PLC0415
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
        from ..models.post_opticomm_appointments_body_appointment_slot_valid_for import PostOpticommAppointmentsBodyAppointmentSlotValidFor # noqa: PLC0415
        d = dict(src_dict)
        valid_for = PostOpticommAppointmentsBodyAppointmentSlotValidFor.from_dict(d.pop("validFor"))




        _appointment_slot_type = d.pop("appointmentSlotType", UNSET)
        appointment_slot_type: PostOpticommAppointmentsBodyAppointmentSlotAppointmentSlotType | Unset
        if isinstance(_appointment_slot_type,  Unset):
            appointment_slot_type = UNSET
        else:
            appointment_slot_type = check_post_opticomm_appointments_body_appointment_slot_appointment_slot_type(_appointment_slot_type)




        post_opticomm_appointments_body_appointment_slot = cls(
            valid_for=valid_for,
            appointment_slot_type=appointment_slot_type,
        )


        post_opticomm_appointments_body_appointment_slot.additional_properties = d
        return post_opticomm_appointments_body_appointment_slot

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
