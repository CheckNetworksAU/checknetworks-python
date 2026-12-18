from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing





T = TypeVar("T", bound="UpdateDataNetworkSiteAddressingBody")



@_attrs_define
class UpdateDataNetworkSiteAddressingBody:
    """ 
        Attributes:
            addressing (PrivateNetworkSiteAddressing): How a routed network's site is addressed. Every address is private
                IPv4 (10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16). No site of a network may overlap another, by its subnet or a
                route; another customer's network may use the same ranges.
     """

    addressing: PrivateNetworkSiteAddressing
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing # noqa: PLC0415
        addressing = self.addressing.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "addressing": addressing,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing # noqa: PLC0415
        d = dict(src_dict)
        addressing = PrivateNetworkSiteAddressing.from_dict(d.pop("addressing"))




        update_data_network_site_addressing_body = cls(
            addressing=addressing,
        )


        update_data_network_site_addressing_body.additional_properties = d
        return update_data_network_site_addressing_body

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
