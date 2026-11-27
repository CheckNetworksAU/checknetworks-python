from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.credit_alert_settings_channels_item import check_credit_alert_settings_channels_item
from ..models.credit_alert_settings_channels_item import CreditAlertSettingsChannelsItem
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.credit_alert_recipient import CreditAlertRecipient





T = TypeVar("T", bound="CreditAlertSettings")



@_attrs_define
class CreditAlertSettings:
    """ Your credit warning settings, as the portal's Credit Alerts page holds them.

        Attributes:
            enabled (bool | Unset):
            thresholds (list[int] | Unset): The percentages of your credit limit a warning is sent at.
            available_thresholds (list[int] | Unset):  Example: [80, 90, 95, 100].
            channels (list[CreditAlertSettingsChannelsItem] | Unset):
            recipients (list[CreditAlertRecipient] | Unset):
            fallback_email (None | str | Unset): Where warnings go while there are no recipients, your billing contact.
     """

    enabled: bool | Unset = UNSET
    thresholds: list[int] | Unset = UNSET
    available_thresholds: list[int] | Unset = UNSET
    channels: list[CreditAlertSettingsChannelsItem] | Unset = UNSET
    recipients: list[CreditAlertRecipient] | Unset = UNSET
    fallback_email: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.credit_alert_recipient import CreditAlertRecipient # noqa: PLC0415
        enabled = self.enabled

        thresholds: list[int] | Unset = UNSET
        if not isinstance(self.thresholds, Unset):
            thresholds = self.thresholds



        available_thresholds: list[int] | Unset = UNSET
        if not isinstance(self.available_thresholds, Unset):
            available_thresholds = self.available_thresholds



        channels: list[str] | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = []
            for channels_item_data in self.channels:
                channels_item: str = channels_item_data
                channels.append(channels_item)



        recipients: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recipients, Unset):
            recipients = []
            for recipients_item_data in self.recipients:
                recipients_item = recipients_item_data.to_dict()
                recipients.append(recipients_item)



        fallback_email: None | str | Unset
        if isinstance(self.fallback_email, Unset):
            fallback_email = UNSET
        else:
            fallback_email = self.fallback_email


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if thresholds is not UNSET:
            field_dict["thresholds"] = thresholds
        if available_thresholds is not UNSET:
            field_dict["availableThresholds"] = available_thresholds
        if channels is not UNSET:
            field_dict["channels"] = channels
        if recipients is not UNSET:
            field_dict["recipients"] = recipients
        if fallback_email is not UNSET:
            field_dict["fallbackEmail"] = fallback_email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.credit_alert_recipient import CreditAlertRecipient # noqa: PLC0415
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        thresholds = cast(list[int], d.pop("thresholds", UNSET))


        available_thresholds = cast(list[int], d.pop("availableThresholds", UNSET))


        _channels = d.pop("channels", UNSET)
        channels: list[CreditAlertSettingsChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = check_credit_alert_settings_channels_item(channels_item_data)



                channels.append(channels_item)


        _recipients = d.pop("recipients", UNSET)
        recipients: list[CreditAlertRecipient] | Unset = UNSET
        if _recipients is not UNSET:
            recipients = []
            for recipients_item_data in _recipients:
                recipients_item = CreditAlertRecipient.from_dict(recipients_item_data)



                recipients.append(recipients_item)


        def _parse_fallback_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fallback_email = _parse_fallback_email(d.pop("fallbackEmail", UNSET))


        credit_alert_settings = cls(
            enabled=enabled,
            thresholds=thresholds,
            available_thresholds=available_thresholds,
            channels=channels,
            recipients=recipients,
            fallback_email=fallback_email,
        )


        credit_alert_settings.additional_properties = d
        return credit_alert_settings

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
