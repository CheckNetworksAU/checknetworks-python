from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem")



@_attrs_define
class OpticommSiteRestrictionSupportingResourceItemOTDBandwidthItem:
    """ 
        Attributes:
            bandwidth (float | Unset):
            bandwidth_type (str | Unset):
            unit_of_measure (str | Unset):
     """

    bandwidth: float | Unset = UNSET
    bandwidth_type: str | Unset = UNSET
    unit_of_measure: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bandwidth = self.bandwidth

        bandwidth_type = self.bandwidth_type

        unit_of_measure = self.unit_of_measure


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if bandwidth is not UNSET:
            field_dict["bandwidth"] = bandwidth
        if bandwidth_type is not UNSET:
            field_dict["bandwidthType"] = bandwidth_type
        if unit_of_measure is not UNSET:
            field_dict["unitOfMeasure"] = unit_of_measure

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bandwidth = d.pop("bandwidth", UNSET)

        bandwidth_type = d.pop("bandwidthType", UNSET)

        unit_of_measure = d.pop("unitOfMeasure", UNSET)

        opticomm_site_restriction_supporting_resource_item_otd_bandwidth_item = cls(
            bandwidth=bandwidth,
            bandwidth_type=bandwidth_type,
            unit_of_measure=unit_of_measure,
        )


        opticomm_site_restriction_supporting_resource_item_otd_bandwidth_item.additional_properties = d
        return opticomm_site_restriction_supporting_resource_item_otd_bandwidth_item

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
