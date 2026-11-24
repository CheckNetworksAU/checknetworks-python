from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="EndUserContact")



@_attrs_define
class EndUserContact:
    """ 
        Attributes:
            contact_name (str | Unset): Name of the Contact Person
            contact_phone (str | Unset): Contact Phone Number
            email_address (str | Unset): Contact Email Address
     """

    contact_name: str | Unset = UNSET
    contact_phone: str | Unset = UNSET
    email_address: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contact_name = self.contact_name

        contact_phone = self.contact_phone

        email_address = self.email_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if email_address is not UNSET:
            field_dict["emailAddress"] = email_address

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contact_name = d.pop("contactName", UNSET)

        contact_phone = d.pop("contactPhone", UNSET)

        email_address = d.pop("emailAddress", UNSET)

        end_user_contact = cls(
            contact_name=contact_name,
            contact_phone=contact_phone,
            email_address=email_address,
        )


        end_user_contact.additional_properties = d
        return end_user_contact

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
