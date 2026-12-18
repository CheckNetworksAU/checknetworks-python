from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sms_origin_type_1 import check_sms_origin_type_1
from ..models.sms_origin_type_1 import SmsOriginType1
from ..models.sms_origin_type_2_type_1 import check_sms_origin_type_2_type_1
from ..models.sms_origin_type_2_type_1 import SmsOriginType2Type1
from ..models.sms_origin_type_3_type_1 import check_sms_origin_type_3_type_1
from ..models.sms_origin_type_3_type_1 import SmsOriginType3Type1
from ..models.webhook_sms_event_data_direction import check_webhook_sms_event_data_direction
from ..models.webhook_sms_event_data_direction import WebhookSmsEventDataDirection
from ..models.webhook_sms_event_data_status import check_webhook_sms_event_data_status
from ..models.webhook_sms_event_data_status import WebhookSmsEventDataStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WebhookSmsEventData")



@_attrs_define
class WebhookSmsEventData:
    """ 
        Attributes:
            message_id (UUID): The message's id. It is the `messageId` from `POST /sms`, and the id `GET
                /sms/messages/{messageId}` reads.
            direction (WebhookSmsEventDataDirection):
            from_ (str): The sender, a number in E.164 format or a sender ID.
            to (str): The recipient number in E.164 format.
            status (WebhookSmsEventDataStatus): As `GET /sms/messages/{messageId}` reports it.
            status_reason (None | str): Present where the status alone is ambiguous. Null otherwise.
            sent_at (datetime.datetime): When the message was sent or received.
            at (datetime.datetime): When it arrived, or when it ended delivered or failed.
            origin (None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset): What sent an outbound
                message: `api` for `POST /sms` and `POST /sms/bulk`, `portal` for a send from the portal, `entra_otp` for an
                Entra MFA code sent with `POST /otp`, and `teams` for a message sent from Microsoft Teams. The digits of an
                `entra_otp` message read `*`. A message received has none: the field is absent, or null in an export. Example:
                api.
            message (None | str | Unset): The text. In `sms.received` only. Null once the text has passed its retention: 90
                days after the message arrived, or 7 days after it was handed on. The stored delivery and the event feed lose it
                then too, so `GET /webhooks/deliveries`, `GET /events` and a redelivery show null.
            message_removed_at (datetime.datetime | Unset): When the text was removed for retention. In `sms.received` only,
                and only once `message` is null for that reason.
            failure_reason (str | Unset): Why it was not delivered: the delivery receipt's reason, the refusal when we
                handed it on, our retries used up, or blocked by our team. In `sms.failed` only. Example: Handset unreachable..
     """

    message_id: UUID
    direction: WebhookSmsEventDataDirection
    from_: str
    to: str
    status: WebhookSmsEventDataStatus
    status_reason: None | str
    sent_at: datetime.datetime
    at: datetime.datetime
    origin: None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset = UNSET
    message: None | str | Unset = UNSET
    message_removed_at: datetime.datetime | Unset = UNSET
    failure_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message_id = str(self.message_id)

        direction: str = self.direction

        from_ = self.from_

        to = self.to

        status: str = self.status

        status_reason: None | str
        status_reason = self.status_reason

        sent_at = self.sent_at.isoformat()

        at = self.at.isoformat()

        origin: None | str | Unset
        if isinstance(self.origin, Unset):
            origin = UNSET
        elif isinstance(self.origin, str):
            origin = self.origin
        elif isinstance(self.origin, str):
            origin = self.origin
        elif isinstance(self.origin, str):
            origin = self.origin
        else:
            origin = self.origin

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        message_removed_at: str | Unset = UNSET
        if not isinstance(self.message_removed_at, Unset):
            message_removed_at = self.message_removed_at.isoformat()

        failure_reason = self.failure_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "messageId": message_id,
            "direction": direction,
            "from": from_,
            "to": to,
            "status": status,
            "statusReason": status_reason,
            "sentAt": sent_at,
            "at": at,
        })
        if origin is not UNSET:
            field_dict["origin"] = origin
        if message is not UNSET:
            field_dict["message"] = message
        if message_removed_at is not UNSET:
            field_dict["messageRemovedAt"] = message_removed_at
        if failure_reason is not UNSET:
            field_dict["failureReason"] = failure_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message_id = UUID(d.pop("messageId"))




        direction = check_webhook_sms_event_data_direction(d.pop("direction"))




        from_ = d.pop("from")

        to = d.pop("to")

        status = check_webhook_sms_event_data_status(d.pop("status"))




        def _parse_status_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_reason = _parse_status_reason(d.pop("statusReason"))


        sent_at = datetime.datetime.fromisoformat(d.pop("sentAt"))




        at = datetime.datetime.fromisoformat(d.pop("at"))




        def _parse_origin(data: object) -> None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_sms_origin_type_1 = check_sms_origin_type_1(data)



                return componentsschemas_sms_origin_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_sms_origin_type_2_type_1 = check_sms_origin_type_2_type_1(data)



                return componentsschemas_sms_origin_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_sms_origin_type_3_type_1 = check_sms_origin_type_3_type_1(data)



                return componentsschemas_sms_origin_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset, data)

        origin = _parse_origin(d.pop("origin", UNSET))


        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


        _message_removed_at = d.pop("messageRemovedAt", UNSET)
        message_removed_at: datetime.datetime | Unset
        if isinstance(_message_removed_at,  Unset):
            message_removed_at = UNSET
        else:
            message_removed_at = datetime.datetime.fromisoformat(_message_removed_at)




        failure_reason = d.pop("failureReason", UNSET)

        webhook_sms_event_data = cls(
            message_id=message_id,
            direction=direction,
            from_=from_,
            to=to,
            status=status,
            status_reason=status_reason,
            sent_at=sent_at,
            at=at,
            origin=origin,
            message=message,
            message_removed_at=message_removed_at,
            failure_reason=failure_reason,
        )


        webhook_sms_event_data.additional_properties = d
        return webhook_sms_event_data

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
