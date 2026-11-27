from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="LinkXeroContactBody")



@_attrs_define
class LinkXeroContactBody:
    """ 
        Attributes:
            contact_id (str | Unset): The Xero contact's ID. Needed unless `create` is `true`.
            create (bool | Unset): Create the end user as a new Xero contact.
     """

    contact_id: str | Unset = UNSET
    create: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        contact_id = self.contact_id

        create = self.create


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if create is not UNSET:
            field_dict["create"] = create

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        contact_id = d.pop("contactId", UNSET)

        create = d.pop("create", UNSET)

        link_xero_contact_body = cls(
            contact_id=contact_id,
            create=create,
        )


        link_xero_contact_body.additional_properties = d
        return link_xero_contact_body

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
