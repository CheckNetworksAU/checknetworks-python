from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PostDelayedOrderNoteBody")



@_attrs_define
class PostDelayedOrderNoteBody:
    """ 
        Attributes:
            reference (str): Reference # of the Pending Order to attach this note to.
                For Example: "PND000000000000"
            text (str): The textual contents of the note.
            author (str | Unset): (Optional) The author to be listed for this note.
            author_role (str | Unset): (Optional) The role of the author who made this note.
            author_id (str | Unset): (Optional) The id of the author who made this note.
     """

    reference: str
    text: str
    author: str | Unset = UNSET
    author_role: str | Unset = UNSET
    author_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        text = self.text

        author = self.author

        author_role = self.author_role

        author_id = self.author_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reference": reference,
            "text": text,
        })
        if author is not UNSET:
            field_dict["author"] = author
        if author_role is not UNSET:
            field_dict["authorRole"] = author_role
        if author_id is not UNSET:
            field_dict["authorId"] = author_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reference = d.pop("reference")

        text = d.pop("text")

        author = d.pop("author", UNSET)

        author_role = d.pop("authorRole", UNSET)

        author_id = d.pop("authorId", UNSET)

        post_delayed_order_note_body = cls(
            reference=reference,
            text=text,
            author=author,
            author_role=author_role,
            author_id=author_id,
        )


        post_delayed_order_note_body.additional_properties = d
        return post_delayed_order_note_body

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
