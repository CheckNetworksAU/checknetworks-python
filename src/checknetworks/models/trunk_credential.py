from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="TrunkCredential")



@_attrs_define
class TrunkCredential:
    """ A trunk's or Residential Line's SIP digest credential, with its password in plain text. Store the password securely.
    The answers that carry it are not cached.

        Attributes:
            username (str): The SIP digest username, which also addresses the trunk on `/trunks/{username}`, or the line on
                `/residential-lines/{username}`. Example: 784512.
            password (str): The SIP password. Example: Xk3pQ9vLm2Rt8YwB4nZc7HsD.
     """

    username: str
    password: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        username = self.username

        password = self.password


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "username": username,
            "password": password,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        username = d.pop("username")

        password = d.pop("password")

        trunk_credential = cls(
            username=username,
            password=password,
        )


        trunk_credential.additional_properties = d
        return trunk_credential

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
