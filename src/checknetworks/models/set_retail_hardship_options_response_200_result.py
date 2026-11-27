from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetRetailHardshipOptionsResponse200Result")



@_attrs_define
class SetRetailHardshipOptionsResponse200Result:
    """ 
        Attributes:
            options (list[str] | Unset):
            minimum (int | Unset): How many must be offered. Example: 6.
     """

    options: list[str] | Unset = UNSET
    minimum: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        options: list[str] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options



        minimum = self.minimum


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if options is not UNSET:
            field_dict["options"] = options
        if minimum is not UNSET:
            field_dict["minimum"] = minimum

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        options = cast(list[str], d.pop("options", UNSET))


        minimum = d.pop("minimum", UNSET)

        set_retail_hardship_options_response_200_result = cls(
            options=options,
            minimum=minimum,
        )


        set_retail_hardship_options_response_200_result.additional_properties = d
        return set_retail_hardship_options_response_200_result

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
