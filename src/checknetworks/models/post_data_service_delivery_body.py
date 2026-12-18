from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_service_delivery_body_to import check_post_data_service_delivery_body_to
from ..models.post_data_service_delivery_body_to import PostDataServiceDeliveryBodyTo
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PostDataServiceDeliveryBody")



@_attrs_define
class PostDataServiceDeliveryBody:
    """ 
        Attributes:
            to (PostDataServiceDeliveryBodyTo): Where to move it. `network` is **not available yet**, and is refused until
                private networks are on sale.
            interconnect_id (UUID | Unset): For `layer2`, the interconnect.
            tag (int | Unset): For `layer2`, the tag you want on the interconnect; left out, we choose one.
            network_id (UUID | Unset): For `network`, the network. **Not available yet**, with private networks.
            dry_run (bool | Unset): Say what the move would do, and change nothing. Default: False.
     """

    to: PostDataServiceDeliveryBodyTo
    interconnect_id: UUID | Unset = UNSET
    tag: int | Unset = UNSET
    network_id: UUID | Unset = UNSET
    dry_run: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        to: str = self.to

        interconnect_id: str | Unset = UNSET
        if not isinstance(self.interconnect_id, Unset):
            interconnect_id = str(self.interconnect_id)

        tag = self.tag

        network_id: str | Unset = UNSET
        if not isinstance(self.network_id, Unset):
            network_id = str(self.network_id)

        dry_run = self.dry_run


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "to": to,
        })
        if interconnect_id is not UNSET:
            field_dict["interconnectId"] = interconnect_id
        if tag is not UNSET:
            field_dict["tag"] = tag
        if network_id is not UNSET:
            field_dict["networkId"] = network_id
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to = check_post_data_service_delivery_body_to(d.pop("to"))




        _interconnect_id = d.pop("interconnectId", UNSET)
        interconnect_id: UUID | Unset
        if isinstance(_interconnect_id,  Unset):
            interconnect_id = UNSET
        else:
            interconnect_id = UUID(_interconnect_id)




        tag = d.pop("tag", UNSET)

        _network_id = d.pop("networkId", UNSET)
        network_id: UUID | Unset
        if isinstance(_network_id,  Unset):
            network_id = UNSET
        else:
            network_id = UUID(_network_id)




        dry_run = d.pop("dryRun", UNSET)

        post_data_service_delivery_body = cls(
            to=to,
            interconnect_id=interconnect_id,
            tag=tag,
            network_id=network_id,
            dry_run=dry_run,
        )


        post_data_service_delivery_body.additional_properties = d
        return post_data_service_delivery_body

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
