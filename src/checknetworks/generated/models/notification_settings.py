from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.notification_settings_usage_notifications import NotificationSettingsUsageNotifications





T = TypeVar("T", bound="NotificationSettings")



@_attrs_define
class NotificationSettings:
    """ Where automated mail goes, and the usage notices sent to your residential end users.

        Attributes:
            notification_email (None | str): The address automated mail goes to, such as a NOC alias. Null sends it to your
                primary or billing contact (`fallbackEmail`). Example: noc@example.com.au.
            fallback_email (None | str): Where mail goes while `notificationEmail` is null. Example:
                accounts@example.com.au.
            usage_notifications (NotificationSettingsUsageNotifications):
     """

    notification_email: None | str
    fallback_email: None | str
    usage_notifications: NotificationSettingsUsageNotifications
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_settings_usage_notifications import NotificationSettingsUsageNotifications # noqa: PLC0415
        notification_email: None | str
        notification_email = self.notification_email

        fallback_email: None | str
        fallback_email = self.fallback_email

        usage_notifications = self.usage_notifications.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "notificationEmail": notification_email,
            "fallbackEmail": fallback_email,
            "usageNotifications": usage_notifications,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_settings_usage_notifications import NotificationSettingsUsageNotifications # noqa: PLC0415
        d = dict(src_dict)
        def _parse_notification_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notification_email = _parse_notification_email(d.pop("notificationEmail"))


        def _parse_fallback_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        fallback_email = _parse_fallback_email(d.pop("fallbackEmail"))


        usage_notifications = NotificationSettingsUsageNotifications.from_dict(d.pop("usageNotifications"))




        notification_settings = cls(
            notification_email=notification_email,
            fallback_email=fallback_email,
            usage_notifications=usage_notifications,
        )


        notification_settings.additional_properties = d
        return notification_settings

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
