from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="NbnSiteRestrictionNote")



@_attrs_define
class NbnSiteRestrictionNote:
    """ 
        Attributes:
            code (str | Unset): nbn's note code. Example: NTD0004.
            reason (str | Unset): nbn's explanation.
            related_to (str | Unset): A relative link to the part of the qualification the note is about, such as
                `#/siteRestriction/supportingResource/id['NTD000000000001']`.
     """

    code: str | Unset = UNSET
    reason: str | Unset = UNSET
    related_to: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        reason = self.reason

        related_to = self.related_to


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if reason is not UNSET:
            field_dict["reason"] = reason
        if related_to is not UNSET:
            field_dict["relatedTo"] = related_to

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        reason = d.pop("reason", UNSET)

        related_to = d.pop("relatedTo", UNSET)

        nbn_site_restriction_note = cls(
            code=code,
            reason=reason,
            related_to=related_to,
        )


        nbn_site_restriction_note.additional_properties = d
        return nbn_site_restriction_note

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
