from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.contact_contact_type import check_contact_contact_type
from ..models.contact_contact_type import ContactContactType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="Contact")



@_attrs_define
class Contact:
    """ 
        Attributes:
            contact_type (ContactContactType | Unset): Type of contact Example: Technician.
            contact_name (str | Unset): Full Name of the contact person
            first_name (str | Unset): A displayable first name for the contact Example: Joe.
            last_name (str | Unset): A displayable last name for the contact Example: Bloggs.
            phone_number (str | Unset): Phone Number for end-user contact Example: +6400000000.
            email_address (str | Unset): Email Address of end-user contact Example: joe.bloggs@example.invalid.
            notes (str | Unset): Any notes regarding communicating with this contact
     """

    contact_type: ContactContactType | Unset = UNSET
    contact_name: str | Unset = UNSET
    first_name: str | Unset = UNSET
    last_name: str | Unset = UNSET
    phone_number: str | Unset = UNSET
    email_address: str | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contact_type: str | Unset = UNSET
        if not isinstance(self.contact_type, Unset):
            contact_type = self.contact_type


        contact_name = self.contact_name

        first_name = self.first_name

        last_name = self.last_name

        phone_number = self.phone_number

        email_address = self.email_address

        notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if contact_type is not UNSET:
            field_dict["contactType"] = contact_type
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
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
        _contact_type = d.pop("contactType", UNSET)
        contact_type: ContactContactType | Unset
        if isinstance(_contact_type,  Unset):
            contact_type = UNSET
        else:
            contact_type = check_contact_contact_type(_contact_type)




        contact_name = d.pop("contactName", UNSET)

        first_name = d.pop("firstName", UNSET)

        last_name = d.pop("lastName", UNSET)

        phone_number = d.pop("phoneNumber", UNSET)

        email_address = d.pop("emailAddress", UNSET)

        notes = d.pop("notes", UNSET)

        contact = cls(
            contact_type=contact_type,
            contact_name=contact_name,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            email_address=email_address,
            notes=notes,
        )


        contact.additional_properties = d
        return contact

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
