from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.interconnect_tag_holder_type import check_interconnect_tag_holder_type
from ..models.interconnect_tag_holder_type import InterconnectTagHolderType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="InterconnectTagHolder")



@_attrs_define
class InterconnectTagHolder:
    """ What holds a tag on your interconnect: one of your data services handed off on it, or a site of one of your private
    networks.

        Attributes:
            type_ (InterconnectTagHolderType): A data service, or a private network site.
            id (None | str | Unset): The service's product reference, as `GET /data/services/{ref}` takes it, or the network
                site's id.
            href (None | str | Unset): The service's own link. Null for a network site.
            service_id (None | str | Unset): The carrier's service reference (AVC), for a service.
            network_id (None | str | Unset): The private network the site belongs to, for a network site.
            network_name (None | str | Unset): That private network's name, for a network site.
     """

    type_: InterconnectTagHolderType
    id: None | str | Unset = UNSET
    href: None | str | Unset = UNSET
    service_id: None | str | Unset = UNSET
    network_id: None | str | Unset = UNSET
    network_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        href: None | str | Unset
        if isinstance(self.href, Unset):
            href = UNSET
        else:
            href = self.href

        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        network_id: None | str | Unset
        if isinstance(self.network_id, Unset):
            network_id = UNSET
        else:
            network_id = self.network_id

        network_name: None | str | Unset
        if isinstance(self.network_name, Unset):
            network_name = UNSET
        else:
            network_name = self.network_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if network_id is not UNSET:
            field_dict["networkId"] = network_id
        if network_name is not UNSET:
            field_dict["networkName"] = network_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_interconnect_tag_holder_type(d.pop("type"))




        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_href(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        href = _parse_href(d.pop("href", UNSET))


        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        def _parse_network_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network_id = _parse_network_id(d.pop("networkId", UNSET))


        def _parse_network_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        network_name = _parse_network_name(d.pop("networkName", UNSET))


        interconnect_tag_holder = cls(
            type_=type_,
            id=id,
            href=href,
            service_id=service_id,
            network_id=network_id,
            network_name=network_name,
        )


        interconnect_tag_holder.additional_properties = d
        return interconnect_tag_holder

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
