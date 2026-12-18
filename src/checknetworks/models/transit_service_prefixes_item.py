from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_service_prefixes_item_ip_version import check_transit_service_prefixes_item_ip_version
from ..models.transit_service_prefixes_item_ip_version import TransitServicePrefixesItemIpVersion
from ..models.transit_service_prefixes_item_role import check_transit_service_prefixes_item_role
from ..models.transit_service_prefixes_item_role import TransitServicePrefixesItemRole
from typing import cast






T = TypeVar("T", bound="TransitServicePrefixesItem")



@_attrs_define
class TransitServicePrefixesItem:
    """ 
        Attributes:
            prefix (str):  Example: 203.0.113.0/29.
            ip_version (TransitServicePrefixesItemIpVersion):
            role (TransitServicePrefixesItemRole):
            gateway (None | str): Our address inside an assigned block, which your equipment routes through. Null when we
                are not the gateway in it, such as a block routed to your router, and on a `linknet`. Example: 203.0.113.1.
            usable_addresses (int | None): With a `gateway`, how many addresses in the block are yours to use: the rest,
                less the network and broadcast addresses of an IPv4 block. Null without a gateway, and for an IPv6 block, whose
                addresses are too many to count: the rest of it is yours. Example: 5.
            local_address (None | str): On a `linknet`, our end, with its prefix length. Null on every other prefix.
                Example: 198.51.100.0/31.
            peer_address (None | str): On a `linknet`, your end, with its prefix length. Null on every other prefix, and on
                a link whose end we have not recorded: contact support for it. Example: 198.51.100.1/31.
     """

    prefix: str
    ip_version: TransitServicePrefixesItemIpVersion
    role: TransitServicePrefixesItemRole
    gateway: None | str
    usable_addresses: int | None
    local_address: None | str
    peer_address: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        ip_version: int = self.ip_version

        role: str = self.role

        gateway: None | str
        gateway = self.gateway

        usable_addresses: int | None
        usable_addresses = self.usable_addresses

        local_address: None | str
        local_address = self.local_address

        peer_address: None | str
        peer_address = self.peer_address


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "prefix": prefix,
            "ipVersion": ip_version,
            "role": role,
            "gateway": gateway,
            "usableAddresses": usable_addresses,
            "localAddress": local_address,
            "peerAddress": peer_address,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix = d.pop("prefix")

        ip_version = check_transit_service_prefixes_item_ip_version(d.pop("ipVersion"))




        role = check_transit_service_prefixes_item_role(d.pop("role"))




        def _parse_gateway(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        gateway = _parse_gateway(d.pop("gateway"))


        def _parse_usable_addresses(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        usable_addresses = _parse_usable_addresses(d.pop("usableAddresses"))


        def _parse_local_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        local_address = _parse_local_address(d.pop("localAddress"))


        def _parse_peer_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        peer_address = _parse_peer_address(d.pop("peerAddress"))


        transit_service_prefixes_item = cls(
            prefix=prefix,
            ip_version=ip_version,
            role=role,
            gateway=gateway,
            usable_addresses=usable_addresses,
            local_address=local_address,
            peer_address=peer_address,
        )


        transit_service_prefixes_item.additional_properties = d
        return transit_service_prefixes_item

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
