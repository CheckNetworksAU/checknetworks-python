from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.interconnect_tag_holder import InterconnectTagHolder





T = TypeVar("T", bound="InterconnectTagsInUseItem")



@_attrs_define
class InterconnectTagsInUseItem:
    """ 
        Attributes:
            tag (int):
            held_by (InterconnectTagHolder): What holds a tag on your interconnect: one of your data services handed off on
                it, or a site of one of your private networks.
     """

    tag: int
    held_by: InterconnectTagHolder
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.interconnect_tag_holder import InterconnectTagHolder # noqa: PLC0415
        tag = self.tag

        held_by = self.held_by.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "tag": tag,
            "heldBy": held_by,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.interconnect_tag_holder import InterconnectTagHolder # noqa: PLC0415
        d = dict(src_dict)
        tag = d.pop("tag")

        held_by = InterconnectTagHolder.from_dict(d.pop("heldBy"))




        interconnect_tags_in_use_item = cls(
            tag=tag,
            held_by=held_by,
        )


        interconnect_tags_in_use_item.additional_properties = d
        return interconnect_tags_in_use_item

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
