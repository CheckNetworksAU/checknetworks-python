from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="TransitServiceLinknetType0")



@_attrs_define
class TransitServiceLinknetType0:
    """ For a BGP service, the link to us each session runs over: an IPv4 `/31` and an IPv6 `/127`, included at no charge.
    Each end is an address with its prefix length. Null for a static service.

        Attributes:
            local_address_v4 (None | str): Our end. Example: 198.51.100.0/31.
            peer_address_v4 (None | str): Your end. Example: 198.51.100.1/31.
            local_address_v6 (None | str): Our end. Example: 2001:db8:0:2000::/127.
            peer_address_v6 (None | str): Your end. Example: 2001:db8:0:2000::1/127.
     """

    local_address_v4: None | str
    peer_address_v4: None | str
    local_address_v6: None | str
    peer_address_v6: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        local_address_v4: None | str
        local_address_v4 = self.local_address_v4

        peer_address_v4: None | str
        peer_address_v4 = self.peer_address_v4

        local_address_v6: None | str
        local_address_v6 = self.local_address_v6

        peer_address_v6: None | str
        peer_address_v6 = self.peer_address_v6


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "localAddressV4": local_address_v4,
            "peerAddressV4": peer_address_v4,
            "localAddressV6": local_address_v6,
            "peerAddressV6": peer_address_v6,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_local_address_v4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        local_address_v4 = _parse_local_address_v4(d.pop("localAddressV4"))


        def _parse_peer_address_v4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        peer_address_v4 = _parse_peer_address_v4(d.pop("peerAddressV4"))


        def _parse_local_address_v6(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        local_address_v6 = _parse_local_address_v6(d.pop("localAddressV6"))


        def _parse_peer_address_v6(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        peer_address_v6 = _parse_peer_address_v6(d.pop("peerAddressV6"))


        transit_service_linknet_type_0 = cls(
            local_address_v4=local_address_v4,
            peer_address_v4=peer_address_v4,
            local_address_v6=local_address_v6,
            peer_address_v6=peer_address_v6,
        )


        transit_service_linknet_type_0.additional_properties = d
        return transit_service_linknet_type_0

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
