from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem")



@_attrs_define
class OpticommSiteRestrictionSupportingProductFeaturesCapacityAvailabilityItem:
    """ 
        Attributes:
            available (bool | Unset):
            capacity (float | Unset):
            feature_type (str | Unset):
            unit_of_measure (str | Unset):
            type_ (str | Unset):
            schema_location (str | Unset):
     """

    available: bool | Unset = UNSET
    capacity: float | Unset = UNSET
    feature_type: str | Unset = UNSET
    unit_of_measure: str | Unset = UNSET
    type_: str | Unset = UNSET
    schema_location: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        available = self.available

        capacity = self.capacity

        feature_type = self.feature_type

        unit_of_measure = self.unit_of_measure

        type_ = self.type_

        schema_location = self.schema_location


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if available is not UNSET:
            field_dict["available"] = available
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if feature_type is not UNSET:
            field_dict["featureType"] = feature_type
        if unit_of_measure is not UNSET:
            field_dict["unitOfMeasure"] = unit_of_measure
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if schema_location is not UNSET:
            field_dict["@schemaLocation"] = schema_location

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available = d.pop("available", UNSET)

        capacity = d.pop("capacity", UNSET)

        feature_type = d.pop("featureType", UNSET)

        unit_of_measure = d.pop("unitOfMeasure", UNSET)

        type_ = d.pop("@type", UNSET)

        schema_location = d.pop("@schemaLocation", UNSET)

        opticomm_site_restriction_supporting_product_features_capacity_availability_item = cls(
            available=available,
            capacity=capacity,
            feature_type=feature_type,
            unit_of_measure=unit_of_measure,
            type_=type_,
            schema_location=schema_location,
        )


        opticomm_site_restriction_supporting_product_features_capacity_availability_item.additional_properties = d
        return opticomm_site_restriction_supporting_product_features_capacity_availability_item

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
