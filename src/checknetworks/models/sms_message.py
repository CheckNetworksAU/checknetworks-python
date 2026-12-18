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
from ..models.sms_origin_type_1 import check_sms_origin_type_1
from ..models.sms_origin_type_1 import SmsOriginType1
from ..models.sms_origin_type_2_type_1 import check_sms_origin_type_2_type_1
from ..models.sms_origin_type_2_type_1 import SmsOriginType2Type1
from ..models.sms_origin_type_3_type_1 import check_sms_origin_type_3_type_1
from ..models.sms_origin_type_3_type_1 import SmsOriginType3Type1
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
            message (str): The message body. Blank once the text is no longer held (90 days, or 7 days after delivery). In
                an Entra MFA code, every digit reads `*`.
            status (SmsMessageStatus): `delivered` and `failed` are final. `pending` means the message may still move:
                queued, awaiting a delivery receipt, or held for review; `statusReason` says which.
            sent_at (datetime.datetime):
            charge_ex_gst (None | str): Our charge to you for this message, in dollars without GST: its rated price for all
                its segments. `0.00` for a message you received, and for one that failed and was never sent, as neither is
                billed. Null while a message you sent is still on its way or has no price yet, and always null to a key limited
                to one end user, which is never shown what we charge you. SMS is billed as one line per account on your invoice;
                `GET /usage/summary` adds these charges up by the number they were sent from. Example: 0.16.
            charge_provisional (bool | None): Whether `chargeExGst` can still change. SMS to Australian mobiles is priced by
                the month's volume: each message carries the band the month had reached when it was sent, and a message that
                takes the month into the next band reprices that month's messages not yet invoiced. So a sent message's charge
                is `true` until the invoice that bills it is issued, then `false`. `false` for a message that is never billed.
                Null to a key limited to one end user. Example: True.
            origin (None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset): What sent an outbound
                message: `api` for `POST /sms` and `POST /sms/bulk`, `portal` for a send from the portal, `entra_otp` for an
                Entra MFA code sent with `POST /otp`, and `teams` for a message sent from Microsoft Teams. The digits of an
                `entra_otp` message read `*`. A message received has none: the field is absent, or null in an export. Example:
                api.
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
    charge_ex_gst: None | str
    charge_provisional: bool | None
    origin: None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset = UNSET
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

        charge_ex_gst: None | str
        charge_ex_gst = self.charge_ex_gst

        charge_provisional: bool | None
        charge_provisional = self.charge_provisional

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
            "chargeExGst": charge_ex_gst,
            "chargeProvisional": charge_provisional,
        })
        if origin is not UNSET:
            field_dict["origin"] = origin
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




        def _parse_charge_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        charge_ex_gst = _parse_charge_ex_gst(d.pop("chargeExGst"))


        def _parse_charge_provisional(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        charge_provisional = _parse_charge_provisional(d.pop("chargeProvisional"))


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


        status_reason = d.pop("statusReason", UNSET)

        sms_message = cls(
            id=id,
            direction=direction,
            from_=from_,
            to=to,
            message=message,
            status=status,
            sent_at=sent_at,
            charge_ex_gst=charge_ex_gst,
            charge_provisional=charge_provisional,
            origin=origin,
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
