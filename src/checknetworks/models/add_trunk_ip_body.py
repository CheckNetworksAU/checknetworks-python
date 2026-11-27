from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AddTrunkIpBody")



@_attrs_define
class AddTrunkIpBody:
    """ 
        Attributes:
            ip_address (str): The IPv4 address or CIDR range from `/24` to `/32`, the single IPv6 address, or the host name,
                to allow. Example: 203.0.113.10.
            description (str | Unset): An optional label for this IP entry. Defaults to `API`.
     """

    ip_address: str
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ip_address = self.ip_address

        description = self.description


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ipAddress": ip_address,
        })
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ip_address = d.pop("ipAddress")

        description = d.pop("description", UNSET)

        add_trunk_ip_body = cls(
            ip_address=ip_address,
            description=description,
        )


        add_trunk_ip_body.additional_properties = d
        return add_trunk_ip_body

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
