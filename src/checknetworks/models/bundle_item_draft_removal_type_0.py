from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="BundleItemDraftRemovalType0")



@_attrs_define
class BundleItemDraftRemovalType0:
    """ When this draft is removed if you do not check it out. Null for anything we never remove. That is a delayed order,
    an order the carrier already has, a draft that has been checked out, a number order or a trunk.

        Attributes:
            removes_at (datetime.datetime):
            keep_limit (datetime.datetime): The latest date Keep (`POST /bundles/{id}/keep`) can move it to. That is 90 days
                from when the draft was made.
            can_keep (bool): Whether Keep would move `removesAt` later.
     """

    removes_at: datetime.datetime
    keep_limit: datetime.datetime
    can_keep: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        removes_at = self.removes_at.isoformat()

        keep_limit = self.keep_limit.isoformat()

        can_keep = self.can_keep


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "removesAt": removes_at,
            "keepLimit": keep_limit,
            "canKeep": can_keep,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        removes_at = datetime.datetime.fromisoformat(d.pop("removesAt"))




        keep_limit = datetime.datetime.fromisoformat(d.pop("keepLimit"))




        can_keep = d.pop("canKeep")

        bundle_item_draft_removal_type_0 = cls(
            removes_at=removes_at,
            keep_limit=keep_limit,
            can_keep=can_keep,
        )


        bundle_item_draft_removal_type_0.additional_properties = d
        return bundle_item_draft_removal_type_0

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
