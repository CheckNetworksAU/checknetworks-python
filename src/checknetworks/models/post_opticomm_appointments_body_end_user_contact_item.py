from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_opticomm_appointments_body_end_user_contact_item_contact_type import check_post_opticomm_appointments_body_end_user_contact_item_contact_type
from ..models.post_opticomm_appointments_body_end_user_contact_item_contact_type import PostOpticommAppointmentsBodyEndUserContactItemContactType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostOpticommAppointmentsBodyEndUserContactItem")



@_attrs_define
class PostOpticommAppointmentsBodyEndUserContactItem:
    """ 
        Attributes:
            contact_name (str):
            phone_number (str):
            contact_type (PostOpticommAppointmentsBodyEndUserContactItemContactType | Unset):
            email_address (str | Unset):
            notes (str | Unset):
     """

    contact_name: str
    phone_number: str
    contact_type: PostOpticommAppointmentsBodyEndUserContactItemContactType | Unset = UNSET
    email_address: str | Unset = UNSET
    notes: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contact_name = self.contact_name

        phone_number = self.phone_number

        contact_type: str | Unset = UNSET
        if not isinstance(self.contact_type, Unset):
            contact_type = self.contact_type


        email_address = self.email_address

        notes = self.notes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "contactName": contact_name,
            "phoneNumber": phone_number,
        })
        if contact_type is not UNSET:
            field_dict["contactType"] = contact_type
        if email_address is not UNSET:
            field_dict["emailAddress"] = email_address
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contact_name = d.pop("contactName")

        phone_number = d.pop("phoneNumber")

        _contact_type = d.pop("contactType", UNSET)
        contact_type: PostOpticommAppointmentsBodyEndUserContactItemContactType | Unset
        if isinstance(_contact_type,  Unset):
            contact_type = UNSET
        else:
            contact_type = check_post_opticomm_appointments_body_end_user_contact_item_contact_type(_contact_type)




        email_address = d.pop("emailAddress", UNSET)

        notes = d.pop("notes", UNSET)

        post_opticomm_appointments_body_end_user_contact_item = cls(
            contact_name=contact_name,
            phone_number=phone_number,
            contact_type=contact_type,
            email_address=email_address,
            notes=notes,
        )


        post_opticomm_appointments_body_end_user_contact_item.additional_properties = d
        return post_opticomm_appointments_body_end_user_contact_item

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
