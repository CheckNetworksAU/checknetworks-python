from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="PrivateNetworkSiteAddressingRoutesItem")



@_attrs_define
class PrivateNetworkSiteAddressingRoutesItem:
    """ 
        Attributes:
            prefix (str):  Example: 10.9.0.0/16.
            next_hop (str):  Example: 10.1.0.2.
     """

    prefix: str
    next_hop: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        next_hop = self.next_hop


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "prefix": prefix,
            "nextHop": next_hop,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix = d.pop("prefix")

        next_hop = d.pop("nextHop")

        private_network_site_addressing_routes_item = cls(
            prefix=prefix,
            next_hop=next_hop,
        )


        private_network_site_addressing_routes_item.additional_properties = d
        return private_network_site_addressing_routes_item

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
