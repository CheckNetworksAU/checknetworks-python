from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_delivery_kind import check_data_service_delivery_kind
from ..models.data_service_delivery_kind import DataServiceDeliveryKind
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DataServiceDelivery")



@_attrs_define
class DataServiceDelivery:
    """ Where a data service is delivered. `internet`: it ends on our network with our addresses. `layer2`: it is handed off
    on one of your interconnects, on `tag`. `network` (not available yet, with private networks): it is a site of one of
    your private networks. `none`: delivered at layer 2 but nowhere yet, as a site removed from its network leaves it.
    `carrier`: bought at layer 3, so the carrier delivers it and it can't be moved.

        Attributes:
            kind (DataServiceDeliveryKind):
            interconnect_id (None | UUID): For `layer2`, the interconnect it is handed off on; otherwise null.
            tag (int | None): For `layer2`, its tag on the interconnect; otherwise null. Example: 300.
            network_id (None | UUID): For `network`, the private network it is a site of; otherwise null.
            network_name (None | str): For `network`, the network's name; otherwise null.
     """

    kind: DataServiceDeliveryKind
    interconnect_id: None | UUID
    tag: int | None
    network_id: None | UUID
    network_name: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        interconnect_id: None | str
        if isinstance(self.interconnect_id, UUID):
            interconnect_id = str(self.interconnect_id)
        else:
            interconnect_id = self.interconnect_id

        tag: int | None
        tag = self.tag

        network_id: None | str
        if isinstance(self.network_id, UUID):
            network_id = str(self.network_id)
        else:
            network_id = self.network_id

        network_name: None | str
        network_name = self.network_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "interconnectId": interconnect_id,
            "tag": tag,
            "networkId": network_id,
            "networkName": network_name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_data_service_delivery_kind(d.pop("kind"))




        def _parse_interconnect_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                interconnect_id_type_0 = UUID(data)



                return interconnect_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        interconnect_id = _parse_interconnect_id(d.pop("interconnectId"))


        def _parse_tag(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        tag = _parse_tag(d.pop("tag"))


        def _parse_network_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                network_id_type_0 = UUID(data)



                return network_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        network_id = _parse_network_id(d.pop("networkId"))


        def _parse_network_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        network_name = _parse_network_name(d.pop("networkName"))


        data_service_delivery = cls(
            kind=kind,
            interconnect_id=interconnect_id,
            tag=tag,
            network_id=network_id,
            network_name=network_name,
        )


        data_service_delivery.additional_properties = d
        return data_service_delivery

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
