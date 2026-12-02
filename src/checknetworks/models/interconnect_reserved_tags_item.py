from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.interconnect_reserved_tags_item_poi import InterconnectReservedTagsItemPoi





T = TypeVar("T", bound="InterconnectReservedTagsItem")



@_attrs_define
class InterconnectReservedTagsItem:
    """ 
        Attributes:
            tag (int): The POI's tag on the port.
            poi (InterconnectReservedTagsItemPoi):
     """

    tag: int
    poi: InterconnectReservedTagsItemPoi
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.interconnect_reserved_tags_item_poi import InterconnectReservedTagsItemPoi # noqa: PLC0415
        tag = self.tag

        poi = self.poi.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "tag": tag,
            "poi": poi,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.interconnect_reserved_tags_item_poi import InterconnectReservedTagsItemPoi # noqa: PLC0415
        d = dict(src_dict)
        tag = d.pop("tag")

        poi = InterconnectReservedTagsItemPoi.from_dict(d.pop("poi"))




        interconnect_reserved_tags_item = cls(
            tag=tag,
            poi=poi,
        )


        interconnect_reserved_tags_item.additional_properties = d
        return interconnect_reserved_tags_item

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
