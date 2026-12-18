from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.private_network_site_addressing_mode import check_private_network_site_addressing_mode
from ..models.private_network_site_addressing_mode import PrivateNetworkSiteAddressingMode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.private_network_site_addressing_routes_item import PrivateNetworkSiteAddressingRoutesItem





T = TypeVar("T", bound="PrivateNetworkSiteAddressing")



@_attrs_define
class PrivateNetworkSiteAddressing:
    """ How a routed network's site is addressed. Every address is private IPv4 (10.0.0.0/8, 172.16.0.0/12 or
    192.168.0.0/16). No site of a network may overlap another, by its subnet or a route; another customer's network may
    use the same ranges.

        Attributes:
            subnet (str): The site's subnet, a /30 or wider, with its host bits zero. Example: 10.1.0.0/24.
            mode (PrivateNetworkSiteAddressingMode): `dhcp`: your router at the site takes an address from our gateway.
                `static`: it uses `staticAddress`.
            gateway (None | str | Unset): Our router's address in the subnet, the site's gateway. Left out, it is the
                subnet's first usable address. Example: 10.1.0.1.
            static_address (None | str | Unset): The address your router at the site uses, with `static` only. Example:
                10.1.0.2.
            routes (list[PrivateNetworkSiteAddressingRoutesItem] | Unset): Ranges behind your router at the site, each
                reached through a next hop inside the subnet. Routing protocols (BGP) are not offered.
     """

    subnet: str
    mode: PrivateNetworkSiteAddressingMode
    gateway: None | str | Unset = UNSET
    static_address: None | str | Unset = UNSET
    routes: list[PrivateNetworkSiteAddressingRoutesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.private_network_site_addressing_routes_item import PrivateNetworkSiteAddressingRoutesItem # noqa: PLC0415
        subnet = self.subnet

        mode: str = self.mode

        gateway: None | str | Unset
        if isinstance(self.gateway, Unset):
            gateway = UNSET
        else:
            gateway = self.gateway

        static_address: None | str | Unset
        if isinstance(self.static_address, Unset):
            static_address = UNSET
        else:
            static_address = self.static_address

        routes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.routes, Unset):
            routes = []
            for routes_item_data in self.routes:
                routes_item = routes_item_data.to_dict()
                routes.append(routes_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "subnet": subnet,
            "mode": mode,
        })
        if gateway is not UNSET:
            field_dict["gateway"] = gateway
        if static_address is not UNSET:
            field_dict["staticAddress"] = static_address
        if routes is not UNSET:
            field_dict["routes"] = routes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.private_network_site_addressing_routes_item import PrivateNetworkSiteAddressingRoutesItem # noqa: PLC0415
        d = dict(src_dict)
        subnet = d.pop("subnet")

        mode = check_private_network_site_addressing_mode(d.pop("mode"))




        def _parse_gateway(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gateway = _parse_gateway(d.pop("gateway", UNSET))


        def _parse_static_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        static_address = _parse_static_address(d.pop("staticAddress", UNSET))


        _routes = d.pop("routes", UNSET)
        routes: list[PrivateNetworkSiteAddressingRoutesItem] | Unset = UNSET
        if _routes is not UNSET:
            routes = []
            for routes_item_data in _routes:
                routes_item = PrivateNetworkSiteAddressingRoutesItem.from_dict(routes_item_data)



                routes.append(routes_item)


        private_network_site_addressing = cls(
            subnet=subnet,
            mode=mode,
            gateway=gateway,
            static_address=static_address,
            routes=routes,
        )


        private_network_site_addressing.additional_properties = d
        return private_network_site_addressing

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
