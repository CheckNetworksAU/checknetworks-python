from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing





T = TypeVar("T", bound="AddDataNetworkSiteBody")



@_attrs_define
class AddDataNetworkSiteBody:
    """ 
        Attributes:
            service_id (str | Unset): The data service, by any reference `/data/services/{ref}` takes. Example:
                PRI000123456789.
            interconnect_id (UUID | Unset): The interconnect, for a port site.
            tag (int | Unset): The VLAN tag on the interconnect, for a port site.
            addressing (PrivateNetworkSiteAddressing | Unset): How a routed network's site is addressed. Every address is
                private IPv4 (10.0.0.0/8, 172.16.0.0/12 or 192.168.0.0/16). No site of a network may overlap another, by its
                subnet or a route; another customer's network may use the same ranges.
     """

    service_id: str | Unset = UNSET
    interconnect_id: UUID | Unset = UNSET
    tag: int | Unset = UNSET
    addressing: PrivateNetworkSiteAddressing | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing # noqa: PLC0415
        service_id = self.service_id

        interconnect_id: str | Unset = UNSET
        if not isinstance(self.interconnect_id, Unset):
            interconnect_id = str(self.interconnect_id)

        tag = self.tag

        addressing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.addressing, Unset):
            addressing = self.addressing.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if interconnect_id is not UNSET:
            field_dict["interconnectId"] = interconnect_id
        if tag is not UNSET:
            field_dict["tag"] = tag
        if addressing is not UNSET:
            field_dict["addressing"] = addressing

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.private_network_site_addressing import PrivateNetworkSiteAddressing # noqa: PLC0415
        d = dict(src_dict)
        service_id = d.pop("serviceId", UNSET)

        _interconnect_id = d.pop("interconnectId", UNSET)
        interconnect_id: UUID | Unset
        if isinstance(_interconnect_id,  Unset):
            interconnect_id = UNSET
        else:
            interconnect_id = UUID(_interconnect_id)




        tag = d.pop("tag", UNSET)

        _addressing = d.pop("addressing", UNSET)
        addressing: PrivateNetworkSiteAddressing | Unset
        if isinstance(_addressing,  Unset):
            addressing = UNSET
        else:
            addressing = PrivateNetworkSiteAddressing.from_dict(_addressing)




        add_data_network_site_body = cls(
            service_id=service_id,
            interconnect_id=interconnect_id,
            tag=tag,
            addressing=addressing,
        )


        add_data_network_site_body.additional_properties = d
        return add_data_network_site_body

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
