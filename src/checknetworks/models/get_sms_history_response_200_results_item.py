from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_sms_history_response_200_results_item_direction import check_get_sms_history_response_200_results_item_direction
from ..models.get_sms_history_response_200_results_item_direction import GetSmsHistoryResponse200ResultsItemDirection
from ..models.get_sms_history_response_200_results_item_status import check_get_sms_history_response_200_results_item_status
from ..models.get_sms_history_response_200_results_item_status import GetSmsHistoryResponse200ResultsItemStatus
from ..models.sms_origin_type_1 import check_sms_origin_type_1
from ..models.sms_origin_type_1 import SmsOriginType1
from ..models.sms_origin_type_2_type_1 import check_sms_origin_type_2_type_1
from ..models.sms_origin_type_2_type_1 import SmsOriginType2Type1
from ..models.sms_origin_type_3_type_1 import check_sms_origin_type_3_type_1
from ..models.sms_origin_type_3_type_1 import SmsOriginType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="GetSmsHistoryResponse200ResultsItem")



@_attrs_define
class GetSmsHistoryResponse200ResultsItem:
    """ 
        Attributes:
            id (str | Unset): Unique message ID.
            direction (GetSmsHistoryResponse200ResultsItemDirection | Unset):
            from_ (str | Unset): Sender number in E.164 format.
            to (str | Unset): Recipient number in E.164 format.
            message (str | Unset): The message body. In an Entra MFA code, every digit reads `*`.
            origin (None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset): What sent an outbound
                message: `api` for `POST /sms` and `POST /sms/bulk`, `portal` for a send from the portal, `entra_otp` for an
                Entra MFA code sent with `POST /otp`, and `teams` for a message sent from Microsoft Teams. The digits of an
                `entra_otp` message read `*`. A message received has none: the field is absent, or null in an export. Example:
                api.
            status (GetSmsHistoryResponse200ResultsItemStatus | Unset): `delivered` and `failed` are final. `pending` means
                the message may still move — queued, awaiting a delivery receipt, or held for review; `statusReason` says which.
            status_reason (str | Unset): Present only where the status alone is ambiguous — most usefully to tell a message
                held for review before sending from one merely in flight. Example: Held for review before sending..
            sent_at (datetime.datetime | Unset):
            created_at (datetime.datetime | None | Unset): When the message was recorded, in UTC.
            updated_at (datetime.datetime | None | Unset): When the message last changed (its status), in UTC.
            charge_ex_gst (None | str | Unset): Our charge to you for this message, in dollars without GST: its rated price
                for all its segments. `0.00` for a message you received, and for one that failed and was never sent, as neither
                is billed. Null while a message you sent is still on its way or has no price yet, and always null to a key
                limited to one end user, which is never shown what we charge you. SMS is billed as one line per account on your
                invoice; `GET /usage/summary` adds these charges up by the number they were sent from. Example: 0.16.
            charge_provisional (bool | None | Unset): Whether `chargeExGst` can still change. SMS to Australian mobiles is
                priced by the month's volume: each message carries the band the month had reached when it was sent, and a
                message that takes the month into the next band reprices that month's messages not yet invoiced. So a sent
                message's charge is `true` until the invoice that bills it is issued, then `false`. `false` for a message that
                is never billed. Null to a key limited to one end user. Example: True.
     """

    id: str | Unset = UNSET
    direction: GetSmsHistoryResponse200ResultsItemDirection | Unset = UNSET
    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    message: str | Unset = UNSET
    origin: None | SmsOriginType1 | SmsOriginType2Type1 | SmsOriginType3Type1 | Unset = UNSET
    status: GetSmsHistoryResponse200ResultsItemStatus | Unset = UNSET
    status_reason: str | Unset = UNSET
    sent_at: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    charge_ex_gst: None | str | Unset = UNSET
    charge_provisional: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction


        from_ = self.from_

        to = self.to

        message = self.message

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

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        status_reason = self.status_reason

        sent_at: str | Unset = UNSET
        if not isinstance(self.sent_at, Unset):
            sent_at = self.sent_at.isoformat()

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        charge_ex_gst: None | str | Unset
        if isinstance(self.charge_ex_gst, Unset):
            charge_ex_gst = UNSET
        else:
            charge_ex_gst = self.charge_ex_gst

        charge_provisional: bool | None | Unset
        if isinstance(self.charge_provisional, Unset):
            charge_provisional = UNSET
        else:
            charge_provisional = self.charge_provisional


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if direction is not UNSET:
            field_dict["direction"] = direction
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if message is not UNSET:
            field_dict["message"] = message
        if origin is not UNSET:
            field_dict["origin"] = origin
        if status is not UNSET:
            field_dict["status"] = status
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if charge_ex_gst is not UNSET:
            field_dict["chargeExGst"] = charge_ex_gst
        if charge_provisional is not UNSET:
            field_dict["chargeProvisional"] = charge_provisional

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: GetSmsHistoryResponse200ResultsItemDirection | Unset
        if isinstance(_direction,  Unset):
            direction = UNSET
        else:
            direction = check_get_sms_history_response_200_results_item_direction(_direction)




        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        message = d.pop("message", UNSET)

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


        _status = d.pop("status", UNSET)
        status: GetSmsHistoryResponse200ResultsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_get_sms_history_response_200_results_item_status(_status)




        status_reason = d.pop("statusReason", UNSET)

        _sent_at = d.pop("sentAt", UNSET)
        sent_at: datetime.datetime | Unset
        if isinstance(_sent_at,  Unset):
            sent_at = UNSET
        else:
            sent_at = datetime.datetime.fromisoformat(_sent_at)




        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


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


        def _parse_charge_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        charge_ex_gst = _parse_charge_ex_gst(d.pop("chargeExGst", UNSET))


        def _parse_charge_provisional(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        charge_provisional = _parse_charge_provisional(d.pop("chargeProvisional", UNSET))


        get_sms_history_response_200_results_item = cls(
            id=id,
            direction=direction,
            from_=from_,
            to=to,
            message=message,
            origin=origin,
            status=status,
            status_reason=status_reason,
            sent_at=sent_at,
            created_at=created_at,
            updated_at=updated_at,
            charge_ex_gst=charge_ex_gst,
            charge_provisional=charge_provisional,
        )


        get_sms_history_response_200_results_item.additional_properties = d
        return get_sms_history_response_200_results_item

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
