from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ResourcePlanningEEFeatures")



@_attrs_define
class ResourcePlanningEEFeatures:
    """ Enterprise Ethernet fibre-build features for the location.

        Attributes:
            fibre_build_category (str | Unset): Fibre-build category (e.g. A).
            is_business_fibre_zone (bool | Unset): Whether the location is within a Business Fibre Zone.
            is_zero_dollar_fbc (bool | Unset): Whether the fibre-build cost is zero-dollar.
            zone (str | Unset): EE zone (e.g. Zone 1).
     """

    fibre_build_category: str | Unset = UNSET
    is_business_fibre_zone: bool | Unset = UNSET
    is_zero_dollar_fbc: bool | Unset = UNSET
    zone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        fibre_build_category = self.fibre_build_category

        is_business_fibre_zone = self.is_business_fibre_zone

        is_zero_dollar_fbc = self.is_zero_dollar_fbc

        zone = self.zone


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if fibre_build_category is not UNSET:
            field_dict["fibreBuildCategory"] = fibre_build_category
        if is_business_fibre_zone is not UNSET:
            field_dict["isBusinessFibreZone"] = is_business_fibre_zone
        if is_zero_dollar_fbc is not UNSET:
            field_dict["isZeroDollarFBC"] = is_zero_dollar_fbc
        if zone is not UNSET:
            field_dict["zone"] = zone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fibre_build_category = d.pop("fibreBuildCategory", UNSET)

        is_business_fibre_zone = d.pop("isBusinessFibreZone", UNSET)

        is_zero_dollar_fbc = d.pop("isZeroDollarFBC", UNSET)

        zone = d.pop("zone", UNSET)

        resource_planning_ee_features = cls(
            fibre_build_category=fibre_build_category,
            is_business_fibre_zone=is_business_fibre_zone,
            is_zero_dollar_fbc=is_zero_dollar_fbc,
            zone=zone,
        )


        resource_planning_ee_features.additional_properties = d
        return resource_planning_ee_features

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
