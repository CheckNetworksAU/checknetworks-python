from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="OfflineAlertSettings")



@_attrs_define
class OfflineAlertSettings:
    """ Service offline alerts: the `service.offline` webhook when one of your live data services has been offline for 10
    minutes, and `service.online` when it is back. Off until you turn them on. Services authenticated by the carrier's
    RADIUS, not ours, are not covered: we hold no session for them. The daily Connection Problems email is separate and
    still comes to the users who turned it on.

        Attributes:
            enabled (bool): Send `service.offline` and `service.online`. Example: True.
            email (bool): Also email each one to the account's recipients for the `serviceOffline` notice type
                (`/account/notice-recipients`), else your technical contact. Sends nothing while `enabled` is false. Example:
                False.
     """

    enabled: bool
    email: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        email = self.email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "enabled": enabled,
            "email": email,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        email = d.pop("email")

        offline_alert_settings = cls(
            enabled=enabled,
            email=email,
        )


        offline_alert_settings.additional_properties = d
        return offline_alert_settings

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
