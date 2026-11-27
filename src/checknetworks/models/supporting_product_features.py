from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.capacity_availability import CapacityAvailability
  from ..models.nbn_bandwidth_measure import NbnBandwidthMeasure





T = TypeVar("T", bound="SupportingProductFeatures")



@_attrs_define
class SupportingProductFeatures:
    """ 
        Attributes:
            type_ (str | Unset): The nbn product the features are for (NFAS, NCAS, NHAS, NWAS). Example: NFAS.
            version (str | Unset):
            multicast (bool | Unset):
            tc2 (bool | Unset):
            capacity_availability (list[CapacityAvailability] | Unset):
            bandwidth_availability (list[NbnBandwidthMeasure] | Unset):
            speed_tier_availability (list[str] | Unset):
     """

    type_: str | Unset = UNSET
    version: str | Unset = UNSET
    multicast: bool | Unset = UNSET
    tc2: bool | Unset = UNSET
    capacity_availability: list[CapacityAvailability] | Unset = UNSET
    bandwidth_availability: list[NbnBandwidthMeasure] | Unset = UNSET
    speed_tier_availability: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.capacity_availability import CapacityAvailability # noqa: PLC0415
        from ..models.nbn_bandwidth_measure import NbnBandwidthMeasure # noqa: PLC0415
        type_ = self.type_

        version = self.version

        multicast = self.multicast

        tc2 = self.tc2

        capacity_availability: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.capacity_availability, Unset):
            capacity_availability = []
            for capacity_availability_item_data in self.capacity_availability:
                capacity_availability_item = capacity_availability_item_data.to_dict()
                capacity_availability.append(capacity_availability_item)



        bandwidth_availability: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bandwidth_availability, Unset):
            bandwidth_availability = []
            for bandwidth_availability_item_data in self.bandwidth_availability:
                bandwidth_availability_item = bandwidth_availability_item_data.to_dict()
                bandwidth_availability.append(bandwidth_availability_item)



        speed_tier_availability: list[str] | Unset = UNSET
        if not isinstance(self.speed_tier_availability, Unset):
            speed_tier_availability = self.speed_tier_availability




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if version is not UNSET:
            field_dict["version"] = version
        if multicast is not UNSET:
            field_dict["multicast"] = multicast
        if tc2 is not UNSET:
            field_dict["TC2"] = tc2
        if capacity_availability is not UNSET:
            field_dict["capacityAvailability"] = capacity_availability
        if bandwidth_availability is not UNSET:
            field_dict["bandwidthAvailability"] = bandwidth_availability
        if speed_tier_availability is not UNSET:
            field_dict["speedTierAvailability"] = speed_tier_availability

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.capacity_availability import CapacityAvailability # noqa: PLC0415
        from ..models.nbn_bandwidth_measure import NbnBandwidthMeasure # noqa: PLC0415
        d = dict(src_dict)
        type_ = d.pop("type", UNSET)

        version = d.pop("version", UNSET)

        multicast = d.pop("multicast", UNSET)

        tc2 = d.pop("TC2", UNSET)

        _capacity_availability = d.pop("capacityAvailability", UNSET)
        capacity_availability: list[CapacityAvailability] | Unset = UNSET
        if _capacity_availability is not UNSET:
            capacity_availability = []
            for capacity_availability_item_data in _capacity_availability:
                capacity_availability_item = CapacityAvailability.from_dict(capacity_availability_item_data)



                capacity_availability.append(capacity_availability_item)


        _bandwidth_availability = d.pop("bandwidthAvailability", UNSET)
        bandwidth_availability: list[NbnBandwidthMeasure] | Unset = UNSET
        if _bandwidth_availability is not UNSET:
            bandwidth_availability = []
            for bandwidth_availability_item_data in _bandwidth_availability:
                bandwidth_availability_item = NbnBandwidthMeasure.from_dict(bandwidth_availability_item_data)



                bandwidth_availability.append(bandwidth_availability_item)


        speed_tier_availability = cast(list[str], d.pop("speedTierAvailability", UNSET))


        supporting_product_features = cls(
            type_=type_,
            version=version,
            multicast=multicast,
            tc2=tc2,
            capacity_availability=capacity_availability,
            bandwidth_availability=bandwidth_availability,
            speed_tier_availability=speed_tier_availability,
        )


        supporting_product_features.additional_properties = d
        return supporting_product_features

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
