from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.layer_2_destination_carriers_item import check_layer_2_destination_carriers_item
from ..models.layer_2_destination_carriers_item import Layer2DestinationCarriersItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="Layer2Destination")



@_attrs_define
class Layer2Destination:
    """ A Layer 2 link destination — one of your active customer-interconnect outer VLANs (S-Tags), where a Layer 2 service
    can be handed off to you.

        Attributes:
            interconnect_ref (str | Unset): The customer interconnect this destination belongs to.
            outer_vlan (int | Unset): The outer VLAN (S-Tag) at the handoff.
            poi_code (str | Unset): The Point of Interconnect code. `0NAT` is a reserved code for a single-tag interconnect
                — one outer VLAN carries all your services across every POI and carrier, rather than a separate tag per POI —
                and therefore serves both NBN and Opticomm.
            poi_name (None | str | Unset): The Point of Interconnect name (null for a `0NAT` destination).
            carriers (list[Layer2DestinationCarriersItem] | Unset): The carrier network(s) this destination serves.
            is_default (bool | Unset): Whether this is the default destination on its interconnect.
     """

    interconnect_ref: str | Unset = UNSET
    outer_vlan: int | Unset = UNSET
    poi_code: str | Unset = UNSET
    poi_name: None | str | Unset = UNSET
    carriers: list[Layer2DestinationCarriersItem] | Unset = UNSET
    is_default: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        interconnect_ref = self.interconnect_ref

        outer_vlan = self.outer_vlan

        poi_code = self.poi_code

        poi_name: None | str | Unset
        if isinstance(self.poi_name, Unset):
            poi_name = UNSET
        else:
            poi_name = self.poi_name

        carriers: list[str] | Unset = UNSET
        if not isinstance(self.carriers, Unset):
            carriers = []
            for carriers_item_data in self.carriers:
                carriers_item: str = carriers_item_data
                carriers.append(carriers_item)



        is_default = self.is_default


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if interconnect_ref is not UNSET:
            field_dict["interconnectRef"] = interconnect_ref
        if outer_vlan is not UNSET:
            field_dict["outerVlan"] = outer_vlan
        if poi_code is not UNSET:
            field_dict["poiCode"] = poi_code
        if poi_name is not UNSET:
            field_dict["poiName"] = poi_name
        if carriers is not UNSET:
            field_dict["carriers"] = carriers
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        interconnect_ref = d.pop("interconnectRef", UNSET)

        outer_vlan = d.pop("outerVlan", UNSET)

        poi_code = d.pop("poiCode", UNSET)

        def _parse_poi_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        poi_name = _parse_poi_name(d.pop("poiName", UNSET))


        _carriers = d.pop("carriers", UNSET)
        carriers: list[Layer2DestinationCarriersItem] | Unset = UNSET
        if _carriers is not UNSET:
            carriers = []
            for carriers_item_data in _carriers:
                carriers_item = check_layer_2_destination_carriers_item(carriers_item_data)



                carriers.append(carriers_item)


        is_default = d.pop("isDefault", UNSET)

        layer_2_destination = cls(
            interconnect_ref=interconnect_ref,
            outer_vlan=outer_vlan,
            poi_code=poi_code,
            poi_name=poi_name,
            carriers=carriers,
            is_default=is_default,
        )


        layer_2_destination.additional_properties = d
        return layer_2_destination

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
