from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetRetailPriceBookResponse200ResultMarkupsByType")



@_attrs_define
class GetRetailPriceBookResponse200ResultMarkupsByType:
    """ Your markups by product type (service category), each a
    percentage of what we charge you. A type not listed uses
    the default markup. Empty when none is set.

        Example:
            {'hosted_pbx': '40.00'}

     """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        get_retail_price_book_response_200_result_markups_by_type = cls(
        )


        get_retail_price_book_response_200_result_markups_by_type.additional_properties = d
        return get_retail_price_book_response_200_result_markups_by_type

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
