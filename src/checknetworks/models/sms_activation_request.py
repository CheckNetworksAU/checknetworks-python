from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sms_activation_request_sender_types_item import check_sms_activation_request_sender_types_item
from ..models.sms_activation_request_sender_types_item import SmsActivationRequestSenderTypesItem
from ..models.sms_activation_request_status import check_sms_activation_request_status
from ..models.sms_activation_request_status import SmsActivationRequestStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="SmsActivationRequest")



@_attrs_define
class SmsActivationRequest:
    """ A request to activate SMS on your account, and where it stands.

        Attributes:
            id (UUID):  Example: 3f2a1b0c-9d8e-4f7a-b6c5-d4e3f2a1b0c9.
            status (SmsActivationRequestStatus): `requested`: waiting for our team. `in_review`: our team is reviewing it,
                and may call you. `active`: SMS is activated. `declined`: see `reason`; you may ask again. `suspended`: sending
                stopped, see `reason`.
            purpose (str): What the messages are for. Example: Appointment reminders for our clinics..
            recipients (str): Who receives them. Example: Patients who booked and gave their mobile number..
            monthly_volume (int): About how many messages a month. Example: 2000.
            sender_types (list[SmsActivationRequestSenderTypesItem]): The kinds of sender you will use: numbers you hold
                with us, numbers you don't, and sender IDs (Alpha SenderIDs).
            sample_messages (str): Messages as you would send them. Example: Reminder: your appointment is tomorrow at
                10:00. Reply C to confirm..
            end_users_send (bool): Whether your customers send SMS through you.
            reason (None | str): Why, written for you, on a declined or suspended request.
            requested_at (datetime.datetime):
            decided_at (datetime.datetime | None): When it was activated, declined or suspended. Null while waiting.
     """

    id: UUID
    status: SmsActivationRequestStatus
    purpose: str
    recipients: str
    monthly_volume: int
    sender_types: list[SmsActivationRequestSenderTypesItem]
    sample_messages: str
    end_users_send: bool
    reason: None | str
    requested_at: datetime.datetime
    decided_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status: str = self.status

        purpose = self.purpose

        recipients = self.recipients

        monthly_volume = self.monthly_volume

        sender_types = []
        for sender_types_item_data in self.sender_types:
            sender_types_item: str = sender_types_item_data
            sender_types.append(sender_types_item)



        sample_messages = self.sample_messages

        end_users_send = self.end_users_send

        reason: None | str
        reason = self.reason

        requested_at = self.requested_at.isoformat()

        decided_at: None | str
        if isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "status": status,
            "purpose": purpose,
            "recipients": recipients,
            "monthlyVolume": monthly_volume,
            "senderTypes": sender_types,
            "sampleMessages": sample_messages,
            "endUsersSend": end_users_send,
            "reason": reason,
            "requestedAt": requested_at,
            "decidedAt": decided_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        status = check_sms_activation_request_status(d.pop("status"))




        purpose = d.pop("purpose")

        recipients = d.pop("recipients")

        monthly_volume = d.pop("monthlyVolume")

        sender_types = []
        _sender_types = d.pop("senderTypes")
        for sender_types_item_data in (_sender_types):
            sender_types_item = check_sms_activation_request_sender_types_item(sender_types_item_data)



            sender_types.append(sender_types_item)


        sample_messages = d.pop("sampleMessages")

        end_users_send = d.pop("endUsersSend")

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        requested_at = datetime.datetime.fromisoformat(d.pop("requestedAt"))




        def _parse_decided_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))


        sms_activation_request = cls(
            id=id,
            status=status,
            purpose=purpose,
            recipients=recipients,
            monthly_volume=monthly_volume,
            sender_types=sender_types,
            sample_messages=sample_messages,
            end_users_send=end_users_send,
            reason=reason,
            requested_at=requested_at,
            decided_at=decided_at,
        )


        sms_activation_request.additional_properties = d
        return sms_activation_request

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
