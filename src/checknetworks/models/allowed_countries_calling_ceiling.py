from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="AllowedCountriesCallingCeiling")



@_attrs_define
class AllowedCountriesCallingCeiling:
    """ The most Check Networks lets your account call. A trunk or line can't be given a calling permission outside
    `callClasses`, and a list can't name a country outside `countries`: either is a `422`. `null` on a side is no limit
    on that side. Ask support to change it.

        Attributes:
            call_classes (list[str] | None): The calling permissions your trunks and lines may hold. `AUEmergency` and
                `AUFreecall` are always in it. Example: ['AUEmergency', 'AUFreecall', 'AUNational', 'AUMobile', 'AU13'].
            countries (list[str] | None): ISO 3166 alpha-2 codes, sorted. Example: ['GB', 'US'].
     """

    call_classes: list[str] | None
    countries: list[str] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        call_classes: list[str] | None
        if isinstance(self.call_classes, list):
            call_classes = self.call_classes


        else:
            call_classes = self.call_classes

        countries: list[str] | None
        if isinstance(self.countries, list):
            countries = self.countries


        else:
            countries = self.countries


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "callClasses": call_classes,
            "countries": countries,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_call_classes(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                call_classes_type_0 = cast(list[str], data)

                return call_classes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        call_classes = _parse_call_classes(d.pop("callClasses"))


        def _parse_countries(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                countries_type_0 = cast(list[str], data)

                return countries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        countries = _parse_countries(d.pop("countries"))


        allowed_countries_calling_ceiling = cls(
            call_classes=call_classes,
            countries=countries,
        )


        allowed_countries_calling_ceiling.additional_properties = d
        return allowed_countries_calling_ceiling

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
