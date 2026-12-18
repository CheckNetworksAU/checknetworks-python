from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_private_network_site_event_data_network_kind import check_webhook_private_network_site_event_data_network_kind
from ..models.webhook_private_network_site_event_data_network_kind import WebhookPrivateNetworkSiteEventDataNetworkKind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WebhookPrivateNetworkSiteEventDataNetwork")



@_attrs_define
class WebhookPrivateNetworkSiteEventDataNetwork:
    """ 
        Attributes:
            id (UUID | Unset):
            name (str | Unset):
            kind (WebhookPrivateNetworkSiteEventDataNetworkKind | Unset):
     """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    kind: WebhookPrivateNetworkSiteEventDataNetworkKind | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if kind is not UNSET:
            field_dict["kind"] = kind

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        name = d.pop("name", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: WebhookPrivateNetworkSiteEventDataNetworkKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_webhook_private_network_site_event_data_network_kind(_kind)




        webhook_private_network_site_event_data_network = cls(
            id=id,
            name=name,
            kind=kind,
        )


        webhook_private_network_site_event_data_network.additional_properties = d
        return webhook_private_network_site_event_data_network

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
