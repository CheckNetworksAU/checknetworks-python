from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="RetailReminderSchedule")



@_attrs_define
class RetailReminderSchedule:
    """ When your end users are reminded of an overdue invoice. These are reminders only. We never suspend an end user
    automatically.

        Attributes:
            enabled (bool): Whether overdue end users are reminded at all. Off until you turn it on. Example: True.
            reminder_days (int): Days after the due date the first reminder is sent. Example: 7.
            final_notice_days (int): Days after the due date the final notice is sent. Must be after the first reminder.
                Example: 14.
            send_notices (bool): Whether we email the reminders to the end user. Turn it off if you chase your end users
                through your own system. We still record the reminder stages. Example: True.
     """

    enabled: bool
    reminder_days: int
    final_notice_days: int
    send_notices: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        reminder_days = self.reminder_days

        final_notice_days = self.final_notice_days

        send_notices = self.send_notices


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "enabled": enabled,
            "reminderDays": reminder_days,
            "finalNoticeDays": final_notice_days,
            "sendNotices": send_notices,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        reminder_days = d.pop("reminderDays")

        final_notice_days = d.pop("finalNoticeDays")

        send_notices = d.pop("sendNotices")

        retail_reminder_schedule = cls(
            enabled=enabled,
            reminder_days=reminder_days,
            final_notice_days=final_notice_days,
            send_notices=send_notices,
        )


        retail_reminder_schedule.additional_properties = d
        return retail_reminder_schedule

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
