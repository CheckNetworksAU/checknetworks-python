from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="RouteMessage")



@_attrs_define
class RouteMessage:
    """ A recording an `ai_agent` route plays to the caller before it connects the call.

        Attributes:
            id (UUID | Unset): Send it as `sipAgent.messageId` in a number's routing. Example:
                5b0e3c52-6a0c-4d0f-9f0e-2b7c1d9a4e11.
            filename (str | Unset): The uploaded file's name. Example: welcome.mp3.
            seconds (int | Unset): How long the message is. Example: 12.
            created_at (datetime.datetime | Unset): When it was uploaded. Example: 2026-12-29T03:15:00+00:00.
     """

    id: UUID | Unset = UNSET
    filename: str | Unset = UNSET
    seconds: int | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        filename = self.filename

        seconds = self.seconds

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if filename is not UNSET:
            field_dict["filename"] = filename
        if seconds is not UNSET:
            field_dict["seconds"] = seconds
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        filename = d.pop("filename", UNSET)

        seconds = d.pop("seconds", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        route_message = cls(
            id=id,
            filename=filename,
            seconds=seconds,
            created_at=created_at,
        )


        route_message.additional_properties = d
        return route_message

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
