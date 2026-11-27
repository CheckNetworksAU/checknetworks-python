from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.notice_status import check_notice_status
from ..models.notice_status import NoticeStatus
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.notice_about_type_0 import NoticeAboutType0





T = TypeVar("T", bound="Notice")



@_attrs_define
class Notice:
    """ A notice we sent you or one of your end users, and what happened to it. No message body is kept, so a notice is told
    by its kind and what it was about.

        Attributes:
            id (UUID):
            created_at (datetime.datetime): When we sent it (or tried to).
            kind (str): What the notice is, e.g. `invoice_issued`, `overdue_notice`, `outage_started`. New kinds may be
                added. Example: overdue_notice.
            kind_label (str):  Example: Overdue Notice.
            channel (str):  Example: mail.
            recipient (str): The address it went to. `Suppressed` for an end user whose contact details are withheld under a
                family violence record. Example: accounts@example.com.au.
            end_user (None | str): The number of the end user it went to, or null for a notice to you. Example: 100042.
            about (None | NoticeAboutType0): What the notice was about, or null.
            status (NoticeStatus): `suppressed` means not sent, because an earlier notice to the address bounced hard or was
                marked as spam.
            error (None | str): Why it failed, bounced or was suppressed.
            attempts (int):
            sent_at (datetime.datetime | None):
            failed_at (datetime.datetime | None):
            last_event_at (datetime.datetime | None): The mail service's latest report on it (delivered, bounced).
     """

    id: UUID
    created_at: datetime.datetime
    kind: str
    kind_label: str
    channel: str
    recipient: str
    end_user: None | str
    about: None | NoticeAboutType0
    status: NoticeStatus
    error: None | str
    attempts: int
    sent_at: datetime.datetime | None
    failed_at: datetime.datetime | None
    last_event_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.notice_about_type_0 import NoticeAboutType0 # noqa: PLC0415
        id = str(self.id)

        created_at = self.created_at.isoformat()

        kind = self.kind

        kind_label = self.kind_label

        channel = self.channel

        recipient = self.recipient

        end_user: None | str
        end_user = self.end_user

        about: dict[str, Any] | None
        if isinstance(self.about, NoticeAboutType0):
            about = self.about.to_dict()
        else:
            about = self.about

        status: str = self.status

        error: None | str
        error = self.error

        attempts = self.attempts

        sent_at: None | str
        if isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        failed_at: None | str
        if isinstance(self.failed_at, datetime.datetime):
            failed_at = self.failed_at.isoformat()
        else:
            failed_at = self.failed_at

        last_event_at: None | str
        if isinstance(self.last_event_at, datetime.datetime):
            last_event_at = self.last_event_at.isoformat()
        else:
            last_event_at = self.last_event_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "createdAt": created_at,
            "kind": kind,
            "kindLabel": kind_label,
            "channel": channel,
            "recipient": recipient,
            "endUser": end_user,
            "about": about,
            "status": status,
            "error": error,
            "attempts": attempts,
            "sentAt": sent_at,
            "failedAt": failed_at,
            "lastEventAt": last_event_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notice_about_type_0 import NoticeAboutType0 # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        kind = d.pop("kind")

        kind_label = d.pop("kindLabel")

        channel = d.pop("channel")

        recipient = d.pop("recipient")

        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        def _parse_about(data: object) -> None | NoticeAboutType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                about_type_0 = NoticeAboutType0.from_dict(data)



                return about_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NoticeAboutType0, data)

        about = _parse_about(d.pop("about"))


        status = check_notice_status(d.pop("status"))




        def _parse_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error = _parse_error(d.pop("error"))


        attempts = d.pop("attempts")

        def _parse_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        sent_at = _parse_sent_at(d.pop("sentAt"))


        def _parse_failed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failed_at_type_0 = datetime.datetime.fromisoformat(data)



                return failed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        failed_at = _parse_failed_at(d.pop("failedAt"))


        def _parse_last_event_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_event_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_event_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_event_at = _parse_last_event_at(d.pop("lastEventAt"))


        notice = cls(
            id=id,
            created_at=created_at,
            kind=kind,
            kind_label=kind_label,
            channel=channel,
            recipient=recipient,
            end_user=end_user,
            about=about,
            status=status,
            error=error,
            attempts=attempts,
            sent_at=sent_at,
            failed_at=failed_at,
            last_event_at=last_event_at,
        )


        notice.additional_properties = d
        return notice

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
