from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="RemoveEndUserSafetyRepresentativeBody")



@_attrs_define
class RemoveEndUserSafetyRepresentativeBody:
    """ 
        Attributes:
            close_login (bool): Whether to close a portal login that didn't come from their appointment. When false, that
                login still works.
     """

    close_login: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        close_login = self.close_login


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "closeLogin": close_login,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        close_login = d.pop("closeLogin")

        remove_end_user_safety_representative_body = cls(
            close_login=close_login,
        )


        remove_end_user_safety_representative_body.additional_properties = d
        return remove_end_user_safety_representative_body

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
