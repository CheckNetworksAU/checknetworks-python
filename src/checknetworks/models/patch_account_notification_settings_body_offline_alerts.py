from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PatchAccountNotificationSettingsBodyOfflineAlerts")



@_attrs_define
class PatchAccountNotificationSettingsBodyOfflineAlerts:
    """ 
        Attributes:
            enabled (bool | Unset): Send `service.offline` and `service.online`.
            email (bool | Unset): Also email them to the `serviceOffline` notice recipients.
     """

    enabled: bool | Unset = UNSET
    email: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        email = self.email


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        email = d.pop("email", UNSET)

        patch_account_notification_settings_body_offline_alerts = cls(
            enabled=enabled,
            email=email,
        )

        return patch_account_notification_settings_body_offline_alerts

