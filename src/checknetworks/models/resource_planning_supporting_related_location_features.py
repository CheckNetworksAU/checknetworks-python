from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ResourcePlanningSupportingRelatedLocationFeatures")



@_attrs_define
class ResourcePlanningSupportingRelatedLocationFeatures:
    """ Location attributes relevant to planning (premise type, land use, flags).

        Attributes:
            is_business_location (bool | Unset): Whether the location is a business premise.
            is_complex_premise (bool | Unset): Whether the premise is complex (e.g. MDU).
            is_critical_service (bool | Unset): Whether a critical service is present.
            is_early_access_available (bool | Unset): Whether early access is available.
            land_use (str | Unset): Land-use classification (e.g. RESIDENTIAL).
            listing_type (str | Unset): Listing type.
            new_developments_charge_applies (bool | Unset): Whether a new-developments charge applies.
            property_type (str | Unset): Property type (e.g. SDU1).
            sa_boundary (str | Unset): Service-area boundary classification.
     """

    is_business_location: bool | Unset = UNSET
    is_complex_premise: bool | Unset = UNSET
    is_critical_service: bool | Unset = UNSET
    is_early_access_available: bool | Unset = UNSET
    land_use: str | Unset = UNSET
    listing_type: str | Unset = UNSET
    new_developments_charge_applies: bool | Unset = UNSET
    property_type: str | Unset = UNSET
    sa_boundary: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        is_business_location = self.is_business_location

        is_complex_premise = self.is_complex_premise

        is_critical_service = self.is_critical_service

        is_early_access_available = self.is_early_access_available

        land_use = self.land_use

        listing_type = self.listing_type

        new_developments_charge_applies = self.new_developments_charge_applies

        property_type = self.property_type

        sa_boundary = self.sa_boundary


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if is_business_location is not UNSET:
            field_dict["isBusinessLocation"] = is_business_location
        if is_complex_premise is not UNSET:
            field_dict["isComplexPremise"] = is_complex_premise
        if is_critical_service is not UNSET:
            field_dict["isCriticalService"] = is_critical_service
        if is_early_access_available is not UNSET:
            field_dict["isEarlyAccessAvailable"] = is_early_access_available
        if land_use is not UNSET:
            field_dict["landUse"] = land_use
        if listing_type is not UNSET:
            field_dict["listingType"] = listing_type
        if new_developments_charge_applies is not UNSET:
            field_dict["newDevelopmentsChargeApplies"] = new_developments_charge_applies
        if property_type is not UNSET:
            field_dict["propertyType"] = property_type
        if sa_boundary is not UNSET:
            field_dict["SABoundary"] = sa_boundary

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_business_location = d.pop("isBusinessLocation", UNSET)

        is_complex_premise = d.pop("isComplexPremise", UNSET)

        is_critical_service = d.pop("isCriticalService", UNSET)

        is_early_access_available = d.pop("isEarlyAccessAvailable", UNSET)

        land_use = d.pop("landUse", UNSET)

        listing_type = d.pop("listingType", UNSET)

        new_developments_charge_applies = d.pop("newDevelopmentsChargeApplies", UNSET)

        property_type = d.pop("propertyType", UNSET)

        sa_boundary = d.pop("SABoundary", UNSET)

        resource_planning_supporting_related_location_features = cls(
            is_business_location=is_business_location,
            is_complex_premise=is_complex_premise,
            is_critical_service=is_critical_service,
            is_early_access_available=is_early_access_available,
            land_use=land_use,
            listing_type=listing_type,
            new_developments_charge_applies=new_developments_charge_applies,
            property_type=property_type,
            sa_boundary=sa_boundary,
        )


        resource_planning_supporting_related_location_features.additional_properties = d
        return resource_planning_supporting_related_location_features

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
