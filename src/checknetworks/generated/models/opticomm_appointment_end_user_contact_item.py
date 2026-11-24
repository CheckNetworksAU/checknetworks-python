from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommAppointmentEndUserContactItem")



@_attrs_define
class OpticommAppointmentEndUserContactItem:
    """ 
        Attributes:
            contact_name (str | Unset):
            contact_type (str | Unset):  Example: Primary Contact.
            phone_number (str | Unset):
            email_address (str | Unset):
            notes (str | Unset):
     """

    contact_name: str | Unset = UNSET
    contact_type: str | Unset = UNSET
    phone_number: str | Unset = UNSET
    email_address: str | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contact_name = self.contact_name

        contact_type = self.contact_type

        phone_number = self.phone_number

        email_address = self.email_address

        notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_type is not UNSET:
            field_dict["contactType"] = contact_type
        if phone_number is not UNSET:
            field_dict["phoneNumber"] = phone_number
        if email_address is not UNSET:
            field_dict["emailAddress"] = email_address
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contact_name = d.pop("contactName", UNSET)

        contact_type = d.pop("contactType", UNSET)

        phone_number = d.pop("phoneNumber", UNSET)

        email_address = d.pop("emailAddress", UNSET)

        notes = d.pop("notes", UNSET)

        opticomm_appointment_end_user_contact_item = cls(
            contact_name=contact_name,
            contact_type=contact_type,
            phone_number=phone_number,
            email_address=email_address,
            notes=notes,
        )


        opticomm_appointment_end_user_contact_item.additional_properties = d
        return opticomm_appointment_end_user_contact_item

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
