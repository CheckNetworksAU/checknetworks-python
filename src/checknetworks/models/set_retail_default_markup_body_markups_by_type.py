from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="SetRetailDefaultMarkupBodyMarkupsByType")



@_attrs_define
class SetRetailDefaultMarkupBodyMarkupsByType:
    """ Your markups by product type, the whole set. A type you leave
    out, or send as null, uses the default markup. Key each markup
    by the product's service category. Examples are `hosted_pbx`,
    `data_and_internet`, `payg_sip_channels`,
    `au_geographic_numbers`, `sms` and `au_mobile_calls`.

        Example:
            {'hosted_pbx': 40, 'data_and_internet': '25.00'}

     """

    additional_properties: dict[str, float | None | str] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            
            field_dict[prop_name] = prop


        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        set_retail_default_markup_body_markups_by_type = cls(
        )


        additional_properties = {}
        for prop_name, prop_dict in d.items():
            def _parse_additional_property(data: object) -> float | None | str:
                if data is None:
                    return data
                return cast(float | None | str, data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        set_retail_default_markup_body_markups_by_type.additional_properties = additional_properties
        return set_retail_default_markup_body_markups_by_type

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> float | None | str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: float | None | str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
