from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="BundleDraftRemovalType0")



@_attrs_define
class BundleDraftRemovalType0:
    """ The first date one of the bundle's drafts is removed if you do not check it out. It also says whether Keep (`POST
    /bundles/{id}/keep`) can still keep any of them. Each item's `draftRemoval` has its own date. Null when none of its
    drafts is removed.

        Attributes:
            removes_at (datetime.datetime):
            drafts (int): How many of its drafts are removed if not checked out.
            can_keep (bool):
     """

    removes_at: datetime.datetime
    drafts: int
    can_keep: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        removes_at = self.removes_at.isoformat()

        drafts = self.drafts

        can_keep = self.can_keep


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "removesAt": removes_at,
            "drafts": drafts,
            "canKeep": can_keep,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        removes_at = datetime.datetime.fromisoformat(d.pop("removesAt"))




        drafts = d.pop("drafts")

        can_keep = d.pop("canKeep")

        bundle_draft_removal_type_0 = cls(
            removes_at=removes_at,
            drafts=drafts,
            can_keep=can_keep,
        )


        bundle_draft_removal_type_0.additional_properties = d
        return bundle_draft_removal_type_0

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
