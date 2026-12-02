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
     """

    prefix: str
    ip_version: TransitServicePrefixesItemIpVersion
    role: TransitServicePrefixesItemRole
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        ip_version: int = self.ip_version

        role: str = self.role


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "prefix": prefix,
            "ipVersion": ip_version,
            "role": role,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix = d.pop("prefix")

        ip_version = check_transit_service_prefixes_item_ip_version(d.pop("ipVersion"))




        role = check_transit_service_prefixes_item_role(d.pop("role"))




        transit_service_prefixes_item = cls(
            prefix=prefix,
            ip_version=ip_version,
            role=role,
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
