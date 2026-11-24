from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="PutAccountAllowedCountriesBody")



@_attrs_define
class PutAccountAllowedCountriesBody:
    """ 
        Attributes:
            allowed_countries (list[str]): ISO 3166 alpha-2 codes, each one of `availableCountries` (the United Kingdom is
                `GB`, not `UK`). Example: ['GB', 'US'].
     """

    allowed_countries: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allowed_countries = self.allowed_countries




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "allowedCountries": allowed_countries,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed_countries = cast(list[str], d.pop("allowedCountries"))


        put_account_allowed_countries_body = cls(
            allowed_countries=allowed_countries,
        )


        put_account_allowed_countries_body.additional_properties = d
        return put_account_allowed_countries_body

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
