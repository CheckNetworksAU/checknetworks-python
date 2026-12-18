from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="TransitOrderAcceptedPrefixesType0LeftOutItem")



@_attrs_define
class TransitOrderAcceptedPrefixesType0LeftOutItem:
    """ 
        Attributes:
            prefix (str):  Example: 198.51.100.0/24.
            origin (int):  Example: 64500.
            reason (None | str): Why we do not accept it, such as it being RPKI invalid. Example: It is RPKI invalid: its
                ROA names another origin than AS64500..
     """

    prefix: str
    origin: int
    reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        origin = self.origin

        reason: None | str
        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "prefix": prefix,
            "origin": origin,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix = d.pop("prefix")

        origin = d.pop("origin")

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        transit_order_accepted_prefixes_type_0_left_out_item = cls(
            prefix=prefix,
            origin=origin,
            reason=reason,
        )


        transit_order_accepted_prefixes_type_0_left_out_item.additional_properties = d
        return transit_order_accepted_prefixes_type_0_left_out_item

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
