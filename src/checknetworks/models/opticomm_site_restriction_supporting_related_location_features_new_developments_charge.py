from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge")



@_attrs_define
class OpticommSiteRestrictionSupportingRelatedLocationFeaturesNewDevelopmentsCharge:
    """ Upstream ProductOfferingPrice (catalog hrefs omitted).

     """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        opticomm_site_restriction_supporting_related_location_features_new_developments_charge = cls(
        )


        opticomm_site_restriction_supporting_related_location_features_new_developments_charge.additional_properties = d
        return opticomm_site_restriction_supporting_related_location_features_new_developments_charge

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
