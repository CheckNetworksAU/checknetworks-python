from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_usage_alert_body_channels_item import check_update_usage_alert_body_channels_item
from ..models.update_usage_alert_body_channels_item import UpdateUsageAlertBodyChannelsItem
from ..models.usage_alert_metric import check_usage_alert_metric
from ..models.usage_alert_metric import UsageAlertMetric
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.usage_alert_recipient_input import UsageAlertRecipientInput





T = TypeVar("T", bound="UpdateUsageAlertBody")



@_attrs_define
class UpdateUsageAlertBody:
    """ 
        Attributes:
            metric (UsageAlertMetric | Unset): What a usage alert watches. `callSpendToday` is call charges today, without
                GST. `callSpendMonth` is call charges this month, without GST. `minutesMonth` is minutes of answered calls this
                month. `smsMonth` is messages sent this month. Days and months run on the Brisbane calendar our bill runs on.
                Only the call metrics can be limited to one trunk.
            trunk (None | str | Unset):
            threshold (float | str | Unset): As on create. We take a JSON number too.
            channels (list[UpdateUsageAlertBodyChannelsItem] | Unset):
            recipients (list[UsageAlertRecipientInput] | Unset):
            enabled (bool | Unset):
     """

    metric: UsageAlertMetric | Unset = UNSET
    trunk: None | str | Unset = UNSET
    threshold: float | str | Unset = UNSET
    channels: list[UpdateUsageAlertBodyChannelsItem] | Unset = UNSET
    recipients: list[UsageAlertRecipientInput] | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.usage_alert_recipient_input import UsageAlertRecipientInput # noqa: PLC0415
        metric: str | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric


        trunk: None | str | Unset
        if isinstance(self.trunk, Unset):
            trunk = UNSET
        else:
            trunk = self.trunk

        threshold: float | str | Unset
        if isinstance(self.threshold, Unset):
            threshold = UNSET
        else:
            threshold = self.threshold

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
        })
        if metric is not UNSET:
            field_dict["metric"] = metric
        if trunk is not UNSET:
            field_dict["trunk"] = trunk
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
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
        _metric = d.pop("metric", UNSET)
        metric: UsageAlertMetric | Unset
        if isinstance(_metric,  Unset):
            metric = UNSET
        else:
            metric = check_usage_alert_metric(_metric)




        def _parse_trunk(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trunk = _parse_trunk(d.pop("trunk", UNSET))


        def _parse_threshold(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        threshold = _parse_threshold(d.pop("threshold", UNSET))


        _channels = d.pop("channels", UNSET)
        channels: list[UpdateUsageAlertBodyChannelsItem] | Unset = UNSET
        if _channels is not UNSET:
            channels = []
            for channels_item_data in _channels:
                channels_item = check_update_usage_alert_body_channels_item(channels_item_data)



                channels.append(channels_item)


        _recipients = d.pop("recipients", UNSET)
        recipients: list[UsageAlertRecipientInput] | Unset = UNSET
        if _recipients is not UNSET:
            recipients = []
            for recipients_item_data in _recipients:
                recipients_item = UsageAlertRecipientInput.from_dict(recipients_item_data)



                recipients.append(recipients_item)


        enabled = d.pop("enabled", UNSET)

        update_usage_alert_body = cls(
            metric=metric,
            trunk=trunk,
            threshold=threshold,
            channels=channels,
            recipients=recipients,
            enabled=enabled,
        )


        update_usage_alert_body.additional_properties = d
        return update_usage_alert_body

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
