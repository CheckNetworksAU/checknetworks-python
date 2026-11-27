from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="TicketMessageAttachmentsItem")



@_attrs_define
class TicketMessageAttachmentsItem:
    """ 
        Attributes:
            id (UUID):  Example: 0192f0c4-5b7e-7c1a-9d3e-2f6a8b4c1d24.
            filename (str):  Example: modem-lights.jpg.
            mime_type (str | Unset):  Example: image/jpeg.
            size_bytes (int | Unset):  Example: 482113.
            is_inline (bool | Unset): True when the file is embedded in the message body, referenced as `cid:<id>`. False
                when it is listed alongside the message.
     """

    id: UUID
    filename: str
    mime_type: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    is_inline: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        filename = self.filename

        mime_type = self.mime_type

        size_bytes = self.size_bytes

        is_inline = self.is_inline


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "filename": filename,
        })
        if mime_type is not UNSET:
            field_dict["mimeType"] = mime_type
        if size_bytes is not UNSET:
            field_dict["sizeBytes"] = size_bytes
        if is_inline is not UNSET:
            field_dict["isInline"] = is_inline

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        filename = d.pop("filename")

        mime_type = d.pop("mimeType", UNSET)

        size_bytes = d.pop("sizeBytes", UNSET)

        is_inline = d.pop("isInline", UNSET)

        ticket_message_attachments_item = cls(
            id=id,
            filename=filename,
            mime_type=mime_type,
            size_bytes=size_bytes,
            is_inline=is_inline,
        )


        ticket_message_attachments_item.additional_properties = d
        return ticket_message_attachments_item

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
