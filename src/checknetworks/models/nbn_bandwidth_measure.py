from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="NbnBandwidthMeasure")



@_attrs_define
class NbnBandwidthMeasure:
    """ A bandwidth nbn measured or estimated, such as a copper line's `DownstreamCurrentAssuredRate` or an NTD's
    `RemainingBandwidthUpstream`.

        Attributes:
            bandwidth_type (str | Unset):  Example: DownstreamCurrentAssuredRate.
            feature_type (str | Unset):  Example: TC4.
            unit_of_measure (str | Unset):  Example: Mbps.
            bandwidth (float | Unset):
     """

    bandwidth_type: str | Unset = UNSET
    feature_type: str | Unset = UNSET
    unit_of_measure: str | Unset = UNSET
    bandwidth: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bandwidth_type = self.bandwidth_type

        feature_type = self.feature_type

        unit_of_measure = self.unit_of_measure

        bandwidth = self.bandwidth


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if bandwidth_type is not UNSET:
            field_dict["bandwidthType"] = bandwidth_type
        if feature_type is not UNSET:
            field_dict["featureType"] = feature_type
        if unit_of_measure is not UNSET:
            field_dict["unitOfMeasure"] = unit_of_measure
        if bandwidth is not UNSET:
            field_dict["bandwidth"] = bandwidth

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bandwidth_type = d.pop("bandwidthType", UNSET)

        feature_type = d.pop("featureType", UNSET)

        unit_of_measure = d.pop("unitOfMeasure", UNSET)

        bandwidth = d.pop("bandwidth", UNSET)

        nbn_bandwidth_measure = cls(
            bandwidth_type=bandwidth_type,
            feature_type=feature_type,
            unit_of_measure=unit_of_measure,
            bandwidth=bandwidth,
        )


        nbn_bandwidth_measure.additional_properties = d
        return nbn_bandwidth_measure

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
