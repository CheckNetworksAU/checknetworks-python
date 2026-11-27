from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_note_author_type import check_end_user_note_author_type
from ..models.end_user_note_author_type import EndUserNoteAuthorType
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="EndUserNote")



@_attrs_define
class EndUserNote:
    """ One of your own notes on an end user. The end user never sees it.

        Attributes:
            id (UUID): The note's public id.
            body (str):
            pinned (bool):
            author (str): Who wrote it. A note added through the API names the key, as "<key name> (API key)".
            author_type (EndUserNoteAuthorType):
            created_at (datetime.datetime | None):
     """

    id: UUID
    body: str
    pinned: bool
    author: str
    author_type: EndUserNoteAuthorType
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        body = self.body

        pinned = self.pinned

        author = self.author

        author_type: str = self.author_type

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "body": body,
            "pinned": pinned,
            "author": author,
            "authorType": author_type,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        body = d.pop("body")

        pinned = d.pop("pinned")

        author = d.pop("author")

        author_type = check_end_user_note_author_type(d.pop("authorType"))




        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        end_user_note = cls(
            id=id,
            body=body,
            pinned=pinned,
            author=author,
            author_type=author_type,
            created_at=created_at,
        )


        end_user_note.additional_properties = d
        return end_user_note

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
