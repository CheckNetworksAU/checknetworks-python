from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="DidNumberIpndType0ErrorsItem")



@_attrs_define
class DidNumberIpndType0ErrorsItem:
    """ 
        Attributes:
            code (str): The IPND's code, as its manager writes it. Example: MS 053.
            meaning (str): What it means, in plain words.
            fix_in_address (bool): True when a field of the emergency address needs correcting.
     """

    code: str
    meaning: str
    fix_in_address: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        meaning = self.meaning

        fix_in_address = self.fix_in_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "meaning": meaning,
            "fixInAddress": fix_in_address,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        meaning = d.pop("meaning")

        fix_in_address = d.pop("fixInAddress")

        did_number_ipnd_type_0_errors_item = cls(
            code=code,
            meaning=meaning,
            fix_in_address=fix_in_address,
        )


        did_number_ipnd_type_0_errors_item.additional_properties = d
        return did_number_ipnd_type_0_errors_item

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
