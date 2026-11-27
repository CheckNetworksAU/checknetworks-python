from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ProvisioningLayer2LinkDestination")



@_attrs_define
class ProvisioningLayer2LinkDestination:
    """ 
        Attributes:
            point_of_presence (str | Unset): Point of Presence of the Peer NNI
            peer_nni (str | Unset): The reference of your Peer NNI this service connects to
     """

    point_of_presence: str | Unset = UNSET
    peer_nni: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        point_of_presence = self.point_of_presence

        peer_nni = self.peer_nni


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if point_of_presence is not UNSET:
            field_dict["pointOfPresence"] = point_of_presence
        if peer_nni is not UNSET:
            field_dict["peerNni"] = peer_nni

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        point_of_presence = d.pop("pointOfPresence", UNSET)

        peer_nni = d.pop("peerNni", UNSET)

        provisioning_layer_2_link_destination = cls(
            point_of_presence=point_of_presence,
            peer_nni=peer_nni,
        )


        provisioning_layer_2_link_destination.additional_properties = d
        return provisioning_layer_2_link_destination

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
