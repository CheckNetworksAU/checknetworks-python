from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_usage_alert_body_channels_item import check_create_usage_alert_body_channels_item
from ..models.create_usage_alert_body_channels_item import CreateUsageAlertBodyChannelsItem
from ..models.usage_alert_metric import check_usage_alert_metric
from ..models.usage_alert_metric import UsageAlertMetric
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.usage_alert_recipient_input import UsageAlertRecipientInput





T = TypeVar("T", bound="CreateUsageAlertBody")



@_attrs_define
class CreateUsageAlertBody:
    """ 
        Attributes:
            metric (UsageAlertMetric): What a usage alert watches. `callSpendToday` is call charges today, without GST.
                `callSpendMonth` is call charges this month, without GST. `minutesMonth` is minutes of answered calls this
                month. `smsMonth` is messages sent this month. Days and months run on the Brisbane calendar our bill runs on.
                Only the call metrics can be limited to one trunk.
            threshold (float | str): Dollars without GST for a spend metric, such as `"50.00"`. Otherwise a whole number,
                such as `"1000"`. It is at least one cent or one unit. We take a JSON number too, such as `1000`. A string keeps
                the cents exact. Example: 50.00.
            trunk (None | str | Unset): One of your SIP trunks, by its `sipUsername`. Use it for a call metric only. Omit it
                or send `null` for the whole account.
            channels (list[CreateUsageAlertBodyChannelsItem] | Unset):
            recipients (list[UsageAlertRecipientInput] | Unset):
            enabled (bool | Unset):  Default: True.
     """

    metric: UsageAlertMetric
    threshold: float | str
    trunk: None | str | Unset = UNSET
    channels: list[CreateUsageAlertBodyChannelsItem] | Unset = UNSET
    recipients: list[UsageAlertRecipientInput] | Unset = UNSET
    enabled: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.usage_alert_recipient_input import UsageAlertRecipientInput # noqa: PLC0415
        metric: str = self.metric

        threshold: float | str
        threshold = self.threshold

        trunk: None | str | Unset
        if isinstance(self.trunk, Unset):
            trunk = UNSET
        else:
            trunk = self.trunk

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



        enabled = self.enabled


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "metric": metric,
            "threshold": threshold,
        })
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if channels is not UNSET:
            field_dict["channels"] = channels
        if recipients is not UNSET:
            field_dict["recipients"] = recipients
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_alert_recipient_input import UsageAlertRecipientInput # noqa: PLC0415
        d = dict(src_dict)
        metric = check_usage_alert_metric(d.pop("metric"))




        def _parse_threshold(data: object) -> float | str:
            return cast(float | str, data)

        threshold = _parse_threshold(d.pop("threshold"))


        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        _channels = d.pop("channels", UNSET)
        channels: list[CreateUsageAlertBodyChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = check_create_usage_alert_body_channels_item(channels_item_data)



                channels.append(channels_item)


        _recipients = d.pop("recipients", UNSET)
        recipients: list[UsageAlertRecipientInput] | Unset = UNSET
        if _recipients is not UNSET:
            recipients = []
            for recipients_item_data in _recipients:
                recipients_item = UsageAlertRecipientInput.from_dict(recipients_item_data)



                recipients.append(recipients_item)


        enabled = d.pop("enabled", UNSET)

        create_usage_alert_body = cls(
            metric=metric,
            threshold=threshold,
            trunk=trunk,
            channels=channels,
            recipients=recipients,
            enabled=enabled,
        )


        create_usage_alert_body.additional_properties = d
        return create_usage_alert_body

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
