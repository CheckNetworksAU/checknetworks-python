from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sms_message_direction import check_sms_message_direction
from ..models.sms_message_direction import SmsMessageDirection
from ..models.sms_message_status import check_sms_message_status
from ..models.sms_message_status import SmsMessageStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="SmsMessage")



@_attrs_define
class SmsMessage:
    """ One SMS sent from or received on your account.

        Attributes:
            id (UUID): The message's id, as `POST /sms` returned it in `messageId`.
            direction (SmsMessageDirection):
            from_ (str): The sender, a number in E.164 format or a sender ID.
            to (str): The recipient number in E.164 format.
            message (str): The message body. Blank once the text is no longer held (90 days, or 7 days after delivery).
            status (SmsMessageStatus): `delivered` and `failed` are final. `pending` means the message may still move:
                queued, awaiting a delivery receipt, or held for review; `statusReason` says which.
            sent_at (datetime.datetime):
            status_reason (str | Unset): Present only where the status alone is ambiguous. Example: Held for review before
                sending..
     """

    id: UUID
    direction: SmsMessageDirection
    from_: str
    to: str
    message: str
    status: SmsMessageStatus
    sent_at: datetime.datetime
    status_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        direction: str = self.direction

        from_ = self.from_

        to = self.to

        message = self.message

        status: str = self.status

        sent_at = self.sent_at.isoformat()

        status_reason = self.status_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "direction": direction,
            "from": from_,
            "to": to,
            "message": message,
            "status": status,
            "sentAt": sent_at,
        })
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        direction = check_sms_message_direction(d.pop("direction"))




        from_ = d.pop("from")

        to = d.pop("to")

        message = d.pop("message")

        status = check_sms_message_status(d.pop("status"))




        sent_at = datetime.datetime.fromisoformat(d.pop("sentAt"))




        status_reason = d.pop("statusReason", UNSET)

        sms_message = cls(
            id=id,
            direction=direction,
            from_=from_,
            to=to,
            message=message,
            status=status,
            sent_at=sent_at,
            status_reason=status_reason,
        )


        sms_message.additional_properties = d
        return sms_message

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
