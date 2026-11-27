from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="Note")



@_attrs_define
class Note:
    """ 
        Attributes:
            text (str | Unset): Text of the note
            date (str | Unset): Date of the note
            author (str | Unset): Author of the note
            author_id (str | Unset): UserID of the author of the note
            role (str | Unset): Role of the user adding the comment.
     """

    text: str | Unset = UNSET
    date: str | Unset = UNSET
    author: str | Unset = UNSET
    author_id: str | Unset = UNSET
    role: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        text = self.text

        date = self.date

        author = self.author

        author_id = self.author_id

        role = self.role


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if text is not UNSET:
            field_dict["text"] = text
        if date is not UNSET:
            field_dict["date"] = date
        if author is not UNSET:
            field_dict["author"] = author
        if author_id is not UNSET:
            field_dict["authorId"] = author_id
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        text = d.pop("text", UNSET)

        date = d.pop("date", UNSET)

        author = d.pop("author", UNSET)

        author_id = d.pop("authorId", UNSET)

        role = d.pop("role", UNSET)

        note = cls(
            text=text,
            date=date,
            author=author,
            author_id=author_id,
            role=role,
        )


        note.additional_properties = d
        return note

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
