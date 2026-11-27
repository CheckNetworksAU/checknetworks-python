from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_message_kind import check_ticket_message_kind
from ..models.ticket_message_kind import TicketMessageKind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.ticket_message_attachments_item import TicketMessageAttachmentsItem





T = TypeVar("T", bound="TicketMessage")



@_attrs_define
class TicketMessage:
    """ One public entry in a ticket's conversation thread.

        Attributes:
            id (UUID): The message's id, as the `ticket.replied` webhook names it in `messageId`. Opaque. Example:
                0192f0c4-5b7e-7c1a-9d3e-2f6a8b4c1d23.
            kind (TicketMessageKind): `reply` is a human message. `event` is a system timeline entry, such as a status
                change.
            author (str): The label shown for the author. It is `Support` for our staff, the user's name for portal users,
                `API` for messages posted through this API, and `System` for event entries. Example: Support.
            body (str): The message body as Markdown.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | None | Unset): The same as `createdAt`. A message is never edited.
            attachments (list[TicketMessageAttachmentsItem] | Unset): Attachment metadata. Download the content from `GET
                /tickets/{ticketRef}/attachments/{attachmentId}`.
     """

    id: UUID
    kind: TicketMessageKind
    author: str
    body: str
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    attachments: list[TicketMessageAttachmentsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_message_attachments_item import TicketMessageAttachmentsItem # noqa: PLC0415
        id = str(self.id)

        kind: str = self.kind

        author = self.author

        body = self.body

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "author": author,
            "body": body,
        })
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if attachments is not UNSET:
            field_dict["attachments"] = attachments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_message_attachments_item import TicketMessageAttachmentsItem # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_ticket_message_kind(d.pop("kind"))




        author = d.pop("author")

        body = d.pop("body")

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        _attachments = d.pop("attachments", UNSET)
        attachments: list[TicketMessageAttachmentsItem] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = TicketMessageAttachmentsItem.from_dict(attachments_item_data)



                attachments.append(attachments_item)


        ticket_message = cls(
            id=id,
            kind=kind,
            author=author,
            body=body,
            created_at=created_at,
            updated_at=updated_at,
            attachments=attachments,
        )


        ticket_message.additional_properties = d
        return ticket_message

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
