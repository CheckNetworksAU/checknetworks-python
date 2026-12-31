from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_sms_activation_request_body_sender_types_item import check_create_sms_activation_request_body_sender_types_item
from ..models.create_sms_activation_request_body_sender_types_item import CreateSmsActivationRequestBodySenderTypesItem
from typing import cast






T = TypeVar("T", bound="CreateSmsActivationRequestBody")



@_attrs_define
class CreateSmsActivationRequestBody:
    """ 
        Attributes:
            purpose (str): What the messages are for. Example: Appointment reminders for our clinics..
            recipients (str): Who receives them. Example: Patients who booked and gave their mobile number..
            monthly_volume (int):  Example: 2000.
            sender_types (list[CreateSmsActivationRequestBodySenderTypesItem]):  Example: ['own_number', 'alpha'].
            sample_messages (str):  Example: Reminder: your appointment is tomorrow at 10:00. Reply C to confirm..
            end_users_send (bool): Whether your customers send SMS through you. Example: False.
     """

    purpose: str
    recipients: str
    monthly_volume: int
    sender_types: list[CreateSmsActivationRequestBodySenderTypesItem]
    sample_messages: str
    end_users_send: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        purpose = self.purpose

        recipients = self.recipients

        monthly_volume = self.monthly_volume

        sender_types = []
        for sender_types_item_data in self.sender_types:
            sender_types_item: str = sender_types_item_data
            sender_types.append(sender_types_item)



        sample_messages = self.sample_messages

        end_users_send = self.end_users_send


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "purpose": purpose,
            "recipients": recipients,
            "monthlyVolume": monthly_volume,
            "senderTypes": sender_types,
            "sampleMessages": sample_messages,
            "endUsersSend": end_users_send,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        purpose = d.pop("purpose")

        recipients = d.pop("recipients")

        monthly_volume = d.pop("monthlyVolume")

        sender_types = []
        _sender_types = d.pop("senderTypes")
        for sender_types_item_data in (_sender_types):
            sender_types_item = check_create_sms_activation_request_body_sender_types_item(sender_types_item_data)



            sender_types.append(sender_types_item)


        sample_messages = d.pop("sampleMessages")

        end_users_send = d.pop("endUsersSend")

        create_sms_activation_request_body = cls(
            purpose=purpose,
            recipients=recipients,
            monthly_volume=monthly_volume,
            sender_types=sender_types,
            sample_messages=sample_messages,
            end_users_send=end_users_send,
        )


        create_sms_activation_request_body.additional_properties = d
        return create_sms_activation_request_body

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
