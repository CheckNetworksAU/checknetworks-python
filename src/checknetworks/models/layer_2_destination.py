from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.layer_2_destination_carriers_item import check_layer_2_destination_carriers_item
from ..models.layer_2_destination_carriers_item import Layer2DestinationCarriersItem
from ..models.layer_2_destination_port_state import check_layer_2_destination_port_state
from ..models.layer_2_destination_port_state import Layer2DestinationPortState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="Layer2Destination")



@_attrs_define
class Layer2Destination:
    """ A Layer 2 link destination. It is one of your active customer-interconnect outer VLANs (S-Tags), where we can hand a
    Layer 2 service off to you.

        Attributes:
            interconnect_id (UUID | Unset): The customer interconnect this destination belongs to, as every other call names
                it: `id` on `GET /data/interconnects`, and `interconnectId` on `POST /data/provisioning/layer2`.
            interconnect_ref (str | Unset): The same as `interconnectId`, kept for compatibility. Use `interconnectId`.
            outer_vlan (int | None | Unset): The POI's tag on the interconnect port, for a per-POI destination. Null for a
                `0NAT` destination. On a single-tag interconnect each service has its own tag on the port, which we give when we
                build the service.
            poi_code (str | Unset): The Point of Interconnect code. `0NAT` is a reserved code for a single-tag interconnect.
                One outer VLAN carries all your services across every POI and carrier, instead of a separate tag per POI. It
                therefore serves both NBN and Opticomm.
            poi_name (None | str | Unset): The Point of Interconnect name. Null for a `0NAT` destination.
            carriers (list[Layer2DestinationCarriersItem] | Unset): The carrier networks this destination serves.
            is_default (bool | Unset): Whether this is the default destination on its interconnect.
            port_state (Layer2DestinationPortState | Unset): The interconnect port's own state, which we read from our
                switch every minute. It is `waiting_for_link` until the port is first up, then `up`, or `down` if it drops. You
                can order services while it waits for link.
            lldp_neighbour (None | str | Unset): The system name your device on the port sends over LLDP, while the port is
                up. Null when the port is not up or no name is sent.
     """

    interconnect_id: UUID | Unset = UNSET
    interconnect_ref: str | Unset = UNSET
    outer_vlan: int | None | Unset = UNSET
    poi_code: str | Unset = UNSET
    poi_name: None | str | Unset = UNSET
    carriers: list[Layer2DestinationCarriersItem] | Unset = UNSET
    is_default: bool | Unset = UNSET
    port_state: Layer2DestinationPortState | Unset = UNSET
    lldp_neighbour: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        interconnect_id: str | Unset = UNSET
        if not isinstance(self.interconnect_id, Unset):
            interconnect_id = str(self.interconnect_id)

        interconnect_ref = self.interconnect_ref

        outer_vlan: int | None | Unset
        if isinstance(self.outer_vlan, Unset):
            outer_vlan = UNSET
        else:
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

        port_state: str | Unset = UNSET
        if not isinstance(self.port_state, Unset):
            port_state = self.port_state


        lldp_neighbour: None | str | Unset
        if isinstance(self.lldp_neighbour, Unset):
            lldp_neighbour = UNSET
        else:
            lldp_neighbour = self.lldp_neighbour


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if interconnect_id is not UNSET:
            field_dict["interconnectId"] = interconnect_id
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
        if port_state is not UNSET:
            field_dict["portState"] = port_state
        if lldp_neighbour is not UNSET:
            field_dict["lldpNeighbour"] = lldp_neighbour

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _interconnect_id = d.pop("interconnectId", UNSET)
        interconnect_id: UUID | Unset
        if isinstance(_interconnect_id,  Unset):
            interconnect_id = UNSET
        else:
            interconnect_id = UUID(_interconnect_id)




        interconnect_ref = d.pop("interconnectRef", UNSET)

        def _parse_outer_vlan(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        outer_vlan = _parse_outer_vlan(d.pop("outerVlan", UNSET))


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

        _port_state = d.pop("portState", UNSET)
        port_state: Layer2DestinationPortState | Unset
        if isinstance(_port_state,  Unset):
            port_state = UNSET
        else:
            port_state = check_layer_2_destination_port_state(_port_state)




        def _parse_lldp_neighbour(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lldp_neighbour = _parse_lldp_neighbour(d.pop("lldpNeighbour", UNSET))


        layer_2_destination = cls(
            interconnect_id=interconnect_id,
            interconnect_ref=interconnect_ref,
            outer_vlan=outer_vlan,
            poi_code=poi_code,
            poi_name=poi_name,
            carriers=carriers,
            is_default=is_default,
            port_state=port_state,
            lldp_neighbour=lldp_neighbour,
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
