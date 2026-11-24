from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="IPAddress")



@_attrs_define
class IPAddress:
    """ 
        Attributes:
            version (str | Unset): The IP Version. "IPv4" or "IPv6"
            subnet (str | Unset): The subnet that this IP Address is from
            address (str | Unset): The IP Address
            reserved (bool | Unset): Whether the IP Address has been reserved in IPAM.
     """

    version: str | Unset = UNSET
    subnet: str | Unset = UNSET
    address: str | Unset = UNSET
    reserved: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        version = self.version

        subnet = self.subnet

        address = self.address

        reserved = self.reserved


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if version is not UNSET:
            field_dict["version"] = version
        if subnet is not UNSET:
            field_dict["subnet"] = subnet
        if address is not UNSET:
            field_dict["address"] = address
        if reserved is not UNSET:
            field_dict["reserved"] = reserved

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version", UNSET)

        subnet = d.pop("subnet", UNSET)

        address = d.pop("address", UNSET)

        reserved = d.pop("reserved", UNSET)

        ip_address = cls(
            version=version,
            subnet=subnet,
            address=address,
            reserved=reserved,
        )


        ip_address.additional_properties = d
        return ip_address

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
