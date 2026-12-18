from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.allowed_countries_available_countries_item import AllowedCountriesAvailableCountriesItem
  from ..models.allowed_countries_calling_ceiling import AllowedCountriesCallingCeiling





T = TypeVar("T", bound="AllowedCountries")



@_attrs_define
class AllowedCountries:
    """ Your account's list of countries its trunks may call.

        Attributes:
            allowed_countries (list[str]): ISO 3166 alpha-2 codes, sorted. Every country until you set a list. Example:
                ['GB', 'US'].
            calling_ceiling (AllowedCountriesCallingCeiling): The most Check Networks lets your account call. A trunk or
                line can't be given a calling permission outside `callClasses`, and a list can't name a country outside
                `countries`: either is a `422`. `null` on a side is no limit on that side. Ask support to change it.
            available_countries (list[AllowedCountriesAvailableCountriesItem]): Every country a list can name, by name,
                within `callingCeiling.countries`. Australia and New Zealand are not among them. Calls to either are never
                international. Calls to New Zealand follow each trunk's `NZMobile` and `NZNational` permissions.
     """

    allowed_countries: list[str]
    calling_ceiling: AllowedCountriesCallingCeiling
    available_countries: list[AllowedCountriesAvailableCountriesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.allowed_countries_available_countries_item import AllowedCountriesAvailableCountriesItem # noqa: PLC0415
        from ..models.allowed_countries_calling_ceiling import AllowedCountriesCallingCeiling # noqa: PLC0415
        allowed_countries = self.allowed_countries



        calling_ceiling = self.calling_ceiling.to_dict()

        available_countries = []
        for available_countries_item_data in self.available_countries:
            available_countries_item = available_countries_item_data.to_dict()
            available_countries.append(available_countries_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "allowedCountries": allowed_countries,
            "callingCeiling": calling_ceiling,
            "availableCountries": available_countries,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.allowed_countries_available_countries_item import AllowedCountriesAvailableCountriesItem # noqa: PLC0415
        from ..models.allowed_countries_calling_ceiling import AllowedCountriesCallingCeiling # noqa: PLC0415
        d = dict(src_dict)
        allowed_countries = cast(list[str], d.pop("allowedCountries"))


        calling_ceiling = AllowedCountriesCallingCeiling.from_dict(d.pop("callingCeiling"))




        available_countries = []
        _available_countries = d.pop("availableCountries")
        for available_countries_item_data in (_available_countries):
            available_countries_item = AllowedCountriesAvailableCountriesItem.from_dict(available_countries_item_data)



            available_countries.append(available_countries_item)


        allowed_countries = cls(
            allowed_countries=allowed_countries,
            calling_ceiling=calling_ceiling,
            available_countries=available_countries,
        )


        allowed_countries.additional_properties = d
        return allowed_countries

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
