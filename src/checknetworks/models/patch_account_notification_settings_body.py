from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.patch_account_notification_settings_body_usage_notifications import PatchAccountNotificationSettingsBodyUsageNotifications





T = TypeVar("T", bound="PatchAccountNotificationSettingsBody")



@_attrs_define
class PatchAccountNotificationSettingsBody:
    """ 
        Attributes:
            notification_email (None | str | Unset):
            usage_notifications (PatchAccountNotificationSettingsBodyUsageNotifications | Unset):
     """

    notification_email: None | str | Unset = UNSET
    usage_notifications: PatchAccountNotificationSettingsBodyUsageNotifications | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.patch_account_notification_settings_body_usage_notifications import PatchAccountNotificationSettingsBodyUsageNotifications # noqa: PLC0415
        notification_email: None | str | Unset
        if isinstance(self.notification_email, Unset):
            notification_email = UNSET
        else:
            notification_email = self.notification_email

        usage_notifications: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage_notifications, Unset):
            usage_notifications = self.usage_notifications.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if notification_email is not UNSET:
            field_dict["notificationEmail"] = notification_email
        if usage_notifications is not UNSET:
            field_dict["usageNotifications"] = usage_notifications

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.patch_account_notification_settings_body_usage_notifications import PatchAccountNotificationSettingsBodyUsageNotifications # noqa: PLC0415
        d = dict(src_dict)
        def _parse_notification_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notification_email = _parse_notification_email(d.pop("notificationEmail", UNSET))


        _usage_notifications = d.pop("usageNotifications", UNSET)
        usage_notifications: PatchAccountNotificationSettingsBodyUsageNotifications | Unset
        if isinstance(_usage_notifications,  Unset):
            usage_notifications = UNSET
        else:
            usage_notifications = PatchAccountNotificationSettingsBodyUsageNotifications.from_dict(_usage_notifications)




        patch_account_notification_settings_body = cls(
            notification_email=notification_email,
            usage_notifications=usage_notifications,
        )


        patch_account_notification_settings_body.additional_properties = d
        return patch_account_notification_settings_body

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
