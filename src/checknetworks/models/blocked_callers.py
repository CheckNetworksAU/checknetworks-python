from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="BlockedCallers")



@_attrs_define
class BlockedCallers:
    """ The callers a number refuses before its routing chain.

        Attributes:
            numbers (list[str]): The blocked numbers. Send them as dialled in Australia or in
                international format (`0412 345 678`, `+61412345678`); they are
                returned in E.164. Calls from them are refused, whatever the number
                routes to. A PUT replaces the list; an empty list blocks no one.
                 Example: ['+61412345678'].
     """

    numbers: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        numbers = self.numbers




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "numbers": numbers,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        numbers = cast(list[str], d.pop("numbers"))


        blocked_callers = cls(
            numbers=numbers,
        )


        blocked_callers.additional_properties = d
        return blocked_callers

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
