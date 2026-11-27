from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="NotificationSettingsUsageNotifications")



@_attrs_define
class NotificationSettingsUsageNotifications:
    """ 
        Attributes:
            enabled (bool): Whether your residential end users are told at 50%, 85% and 100% of their data allowance. It is
                off by default. The notices go out under your name, and we bill the SMS to you.
            sms_sender (None | str): The approved sender the SMS go from. Null sends email only. Example: ACME.
            available_senders (list[str]): The approved senders you may send as.
     """

    enabled: bool
    sms_sender: None | str
    available_senders: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        sms_sender: None | str
        sms_sender = self.sms_sender

        available_senders = self.available_senders




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "enabled": enabled,
            "smsSender": sms_sender,
            "availableSenders": available_senders,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        def _parse_sms_sender(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sms_sender = _parse_sms_sender(d.pop("smsSender"))


        available_senders = cast(list[str], d.pop("availableSenders"))


        notification_settings_usage_notifications = cls(
            enabled=enabled,
            sms_sender=sms_sender,
            available_senders=available_senders,
        )


        notification_settings_usage_notifications.additional_properties = d
        return notification_settings_usage_notifications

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
