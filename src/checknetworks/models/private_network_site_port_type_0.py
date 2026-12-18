from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="PrivateNetworkSitePortType0")



@_attrs_define
class PrivateNetworkSitePortType0:
    """ The interconnect and tag, for a `port` site.

        Attributes:
            interconnect_id (UUID | Unset): The interconnect's `id`, as `/data/interconnects` lists it.
            tag (int | Unset): The VLAN tag the site uses on the interconnect.
     """

    interconnect_id: UUID | Unset = UNSET
    tag: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        interconnect_id: str | Unset = UNSET
        if not isinstance(self.interconnect_id, Unset):
            interconnect_id = str(self.interconnect_id)

        tag = self.tag


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if interconnect_id is not UNSET:
            field_dict["interconnectId"] = interconnect_id
        if tag is not UNSET:
            field_dict["tag"] = tag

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




        tag = d.pop("tag", UNSET)

        private_network_site_port_type_0 = cls(
            interconnect_id=interconnect_id,
            tag=tag,
        )


        private_network_site_port_type_0.additional_properties = d
        return private_network_site_port_type_0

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
