from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CapacityAvailability")



@_attrs_define
class CapacityAvailability:
    """ 
        Attributes:
            feature_type (str | Unset):  Example: TC2.
            capacity (int | Unset):
            unit_of_measure (str | Unset):
            available (bool | Unset):
            high_speed_not_less_than (bool | Unset):
     """

    feature_type: str | Unset = UNSET
    capacity: int | Unset = UNSET
    unit_of_measure: str | Unset = UNSET
    available: bool | Unset = UNSET
    high_speed_not_less_than: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        feature_type = self.feature_type

        capacity = self.capacity

        unit_of_measure = self.unit_of_measure

        available = self.available

        high_speed_not_less_than = self.high_speed_not_less_than


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if feature_type is not UNSET:
            field_dict["featureType"] = feature_type
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if unit_of_measure is not UNSET:
            field_dict["unitOfMeasure"] = unit_of_measure
        if available is not UNSET:
            field_dict["available"] = available
        if high_speed_not_less_than is not UNSET:
            field_dict["highSpeedNotLessThan"] = high_speed_not_less_than

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        feature_type = d.pop("featureType", UNSET)

        capacity = d.pop("capacity", UNSET)

        unit_of_measure = d.pop("unitOfMeasure", UNSET)

        available = d.pop("available", UNSET)

        high_speed_not_less_than = d.pop("highSpeedNotLessThan", UNSET)

        capacity_availability = cls(
            feature_type=feature_type,
            capacity=capacity,
            unit_of_measure=unit_of_measure,
            available=available,
            high_speed_not_less_than=high_speed_not_less_than,
        )


        capacity_availability.additional_properties = d
        return capacity_availability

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
