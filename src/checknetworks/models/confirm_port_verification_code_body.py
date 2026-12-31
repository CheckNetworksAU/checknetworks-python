from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ConfirmPortVerificationCodeBody")



@_attrs_define
class ConfirmPortVerificationCodeBody:
    """ 
        Attributes:
            code (str):  Example: 123456.
            holder_present (bool): Your confirmation that the holder of this number is with you
                now and has the phone that received the code. We record it on
                the port with the API key that sent it. Must be `true`.
                 Example: True.
     """

    code: str
    holder_present: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        holder_present = self.holder_present


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "holderPresent": holder_present,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        holder_present = d.pop("holderPresent")

        confirm_port_verification_code_body = cls(
            code=code,
            holder_present=holder_present,
        )


        confirm_port_verification_code_body.additional_properties = d
        return confirm_port_verification_code_body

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
