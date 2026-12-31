from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.usage_alert_channels_item import check_usage_alert_channels_item
from ..models.usage_alert_channels_item import UsageAlertChannelsItem
from ..models.usage_alert_metric import check_usage_alert_metric
from ..models.usage_alert_metric import UsageAlertMetric
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.usage_alert_recipient import UsageAlertRecipient





T = TypeVar("T", bound="UsageAlert")



@_attrs_define
class UsageAlert:
    """ A usage alert: when the metric reaches the threshold, we email and text the alert's own recipients once for that day
    or month, and send a `usageAlert.triggered` webhook event.

        Attributes:
            id (UUID): The alert's public id. Example: 3b9e6f2c-8a41-4d7e-b5c2-91f0a6d4e8b3.
            metric (UsageAlertMetric): What a usage alert watches. `callSpendToday` is call charges today, without GST.
                `callSpendMonth` is call charges this month, without GST. `minutesMonth` is minutes of answered calls this
                month. `smsMonth` is messages sent this month. Days and months run on the Brisbane calendar our bill runs on.
                Only the call metrics can be limited to one trunk.
            trunk (None | str): The SIP trunk the alert watches, by its `sipUsername`. An alert set in the portal can watch
                a Teams Direct Routing service, shown by its `label`, or a Voice API application, shown by its `id`. `null`
                watches the whole account. Only the call metrics take a trunk. Example: acme-sip-01.
            threshold (str): Dollars without GST for a spend metric (`"50.00"`), otherwise a whole number of minutes or
                messages (`"1000"`). Example: 50.00.
            currency (None | str): The threshold's currency for a spend metric. `null` otherwise. Example: AUD.
            channels (list[UsageAlertChannelsItem]): How the alert's recipients are told. Empty sends only the webhook
                event.
            recipients (list[UsageAlertRecipient]): Who this alert goes to, oldest first. It takes up to 10 addresses and 10
                mobiles. We tell only these people. There is no fallback to your billing contact or your credit alert
                recipients. An alert with none sends only the webhook event.
            enabled (bool):
            last_fired_at (datetime.datetime | None): When the alert last went off. `null` if it never has.
            last_fired_period (None | str): The day (`YYYY-MM-DD`) or month (`YYYY-MM`) it last went off for.
            created_at (datetime.datetime | None):
     """

    id: UUID
    metric: UsageAlertMetric
    trunk: None | str
    threshold: str
    currency: None | str
    channels: list[UsageAlertChannelsItem]
    recipients: list[UsageAlertRecipient]
    enabled: bool
    last_fired_at: datetime.datetime | None
    last_fired_period: None | str
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.usage_alert_recipient import UsageAlertRecipient # noqa: PLC0415
        id = str(self.id)

        metric: str = self.metric

        trunk: None | str
        trunk = self.trunk

        threshold = self.threshold

        currency: None | str
        currency = self.currency

        channels = []
        for channels_item_data in self.channels:
            channels_item: str = channels_item_data
            channels.append(channels_item)



        recipients = []
        for recipients_item_data in self.recipients:
            recipients_item = recipients_item_data.to_dict()
            recipients.append(recipients_item)



        enabled = self.enabled

        last_fired_at: None | str
        if isinstance(self.last_fired_at, datetime.datetime):
            last_fired_at = self.last_fired_at.isoformat()
        else:
            last_fired_at = self.last_fired_at

        last_fired_period: None | str
        last_fired_period = self.last_fired_period

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "metric": metric,
            "trunk": trunk,
            "threshold": threshold,
            "currency": currency,
            "channels": channels,
            "recipients": recipients,
            "enabled": enabled,
            "lastFiredAt": last_fired_at,
            "lastFiredPeriod": last_fired_period,
            "createdAt": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_alert_recipient import UsageAlertRecipient # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        metric = check_usage_alert_metric(d.pop("metric"))




        def _parse_trunk(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trunk = _parse_trunk(d.pop("trunk"))


        threshold = d.pop("threshold")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))


        channels = []
        _channels = d.pop("channels")
        for channels_item_data in (_channels):
            channels_item = check_usage_alert_channels_item(channels_item_data)



            channels.append(channels_item)


        recipients = []
        _recipients = d.pop("recipients")
        for recipients_item_data in (_recipients):
            recipients_item = UsageAlertRecipient.from_dict(recipients_item_data)



            recipients.append(recipients_item)


        enabled = d.pop("enabled")

        def _parse_last_fired_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_fired_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_fired_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_fired_at = _parse_last_fired_at(d.pop("lastFiredAt"))


        def _parse_last_fired_period(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_fired_period = _parse_last_fired_period(d.pop("lastFiredPeriod"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("createdAt"))


        usage_alert = cls(
            id=id,
            metric=metric,
            trunk=trunk,
            threshold=threshold,
            currency=currency,
            channels=channels,
            recipients=recipients,
            enabled=enabled,
            last_fired_at=last_fired_at,
            last_fired_period=last_fired_period,
            created_at=created_at,
        )


        usage_alert.additional_properties = d
        return usage_alert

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
