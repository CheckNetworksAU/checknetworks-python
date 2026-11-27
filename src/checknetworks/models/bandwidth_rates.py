from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BandwidthRates")



@_attrs_define
class BandwidthRates:
    """ 
        Attributes:
            bandwidth_rate (int | Unset):
            feature_type (str | Unset):
            unit_of_measure (str | Unset):
            supported (bool | Unset):
     """

    bandwidth_rate: int | Unset = UNSET
    feature_type: str | Unset = UNSET
    unit_of_measure: str | Unset = UNSET
    supported: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bandwidth_rate = self.bandwidth_rate

        feature_type = self.feature_type

        unit_of_measure = self.unit_of_measure

        supported = self.supported


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if bandwidth_rate is not UNSET:
            field_dict["bandwidthRate"] = bandwidth_rate
        if feature_type is not UNSET:
            field_dict["featureType"] = feature_type
        if unit_of_measure is not UNSET:
            field_dict["unitOfMeasure"] = unit_of_measure
        if supported is not UNSET:
            field_dict["supported"] = supported

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bandwidth_rate = d.pop("bandwidthRate", UNSET)

        feature_type = d.pop("featureType", UNSET)

        unit_of_measure = d.pop("unitOfMeasure", UNSET)

        supported = d.pop("supported", UNSET)

        bandwidth_rates = cls(
            bandwidth_rate=bandwidth_rate,
            feature_type=feature_type,
            unit_of_measure=unit_of_measure,
            supported=supported,
        )


        bandwidth_rates.additional_properties = d
        return bandwidth_rates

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
