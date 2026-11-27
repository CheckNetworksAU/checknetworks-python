from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PortInRequestAuthorityHolder")



@_attrs_define
class PortInRequestAuthorityHolder:
    """ Send the port to the number's holder to give the Porting Authority, instead of giving it in `consents`. It works for
    any port but `Mob`. We save the port in `awaiting_authority` and email the holder a link on your end-user portal.

        Attributes:
            name (str):  Example: Sam Taylor.
            email (str):  Example: sam@example.com.
     """

    name: str
    email: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        email = self.email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "email": email,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        email = d.pop("email")

        port_in_request_authority_holder = cls(
            name=name,
            email=email,
        )


        port_in_request_authority_holder.additional_properties = d
        return port_in_request_authority_holder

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
