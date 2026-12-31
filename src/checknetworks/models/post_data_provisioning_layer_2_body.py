from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="PostDataProvisioningLayer2Body")



@_attrs_define
class PostDataProvisioningLayer2Body:
    """ 
        Attributes:
            order_number (str): The Order to provision (your PND reference or the carrier order number).
            interconnect_id (UUID | Unset): The interconnect to hand this service off on, from GET /data/interconnects or
                GET /data/layer2/destinations. Leave it out to use your default destination for the order's POI. We choose the
                outer VLAN (S-Tag) on it from that POI.
            handoff (UUID | Unset): The same as `interconnectId`, kept for compatibility. Use `interconnectId`. Both with
                different values is a `422`.
            c_tag (int | Unset): The inner VLAN (C-Tag) to use for this service, if you want
                to pick it. It is refused when it is reserved or in use on the
                handoff it lands on, as
                `GET /data/interconnects/{interconnectId}/tags/{tag}` answers.
                If another of your pending orders has already chosen it, it
                is accepted with a warning in `warnings`: the service built
                first keeps the tag, and the other is refused when it is
                built.

                If you leave it out, we allocate the lowest free one and
                return it to you.

                Either way, we allocate the tags as soon as you ask, not when
                the carrier finishes. You can configure your own side
                immediately, and a tag we allocate is never given to another
                order meanwhile.

                On a per-POI interconnect, each service rides the carrier's
                own inner tag inside its POI's tag, so a tag can't be chosen:
                a `cTag` is refused with `422`. Leave it out. `cTag` in the
                answer is then null until we build the service, and is the
                carrier's inner tag after.
     """

    order_number: str
    interconnect_id: UUID | Unset = UNSET
    handoff: UUID | Unset = UNSET
    c_tag: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_number = self.order_number

        interconnect_id: str | Unset = UNSET
        if not isinstance(self.interconnect_id, Unset):
            interconnect_id = str(self.interconnect_id)

        handoff: str | Unset = UNSET
        if not isinstance(self.handoff, Unset):
            handoff = str(self.handoff)

        c_tag = self.c_tag


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderNumber": order_number,
        })
        if interconnect_id is not UNSET:
            field_dict["interconnectId"] = interconnect_id
        if handoff is not UNSET:
            field_dict["handoff"] = handoff
        if c_tag is not UNSET:
            field_dict["cTag"] = c_tag

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_number = d.pop("orderNumber")

        _interconnect_id = d.pop("interconnectId", UNSET)
        interconnect_id: UUID | Unset
        if isinstance(_interconnect_id,  Unset):
            interconnect_id = UNSET
        else:
            interconnect_id = UUID(_interconnect_id)




        _handoff = d.pop("handoff", UNSET)
        handoff: UUID | Unset
        if isinstance(_handoff,  Unset):
            handoff = UNSET
        else:
            handoff = UUID(_handoff)




        c_tag = d.pop("cTag", UNSET)

        post_data_provisioning_layer_2_body = cls(
            order_number=order_number,
            interconnect_id=interconnect_id,
            handoff=handoff,
            c_tag=c_tag,
        )


        post_data_provisioning_layer_2_body.additional_properties = d
        return post_data_provisioning_layer_2_body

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
