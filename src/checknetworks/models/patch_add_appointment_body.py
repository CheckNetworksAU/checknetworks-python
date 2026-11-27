from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PatchAddAppointmentBody")



@_attrs_define
class PatchAddAppointmentBody:
    """ 
        Attributes:
            order_id (str): NBN Order ID to have the appointment attached to it.
                For Example: "ORD000000000000"
            appointment_id (str): NBN Appointment ID to be attached to this order.
                For Example: "APT000000000000"
     """

    order_id: str
    appointment_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_id = self.order_id

        appointment_id = self.appointment_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderId": order_id,
            "appointmentId": appointment_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_id = d.pop("orderId")

        appointment_id = d.pop("appointmentId")

        patch_add_appointment_body = cls(
            order_id=order_id,
            appointment_id=appointment_id,
        )


        patch_add_appointment_body.additional_properties = d
        return patch_add_appointment_body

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
