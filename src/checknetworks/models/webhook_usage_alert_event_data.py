from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.usage_alert_metric import check_usage_alert_metric
from ..models.usage_alert_metric import UsageAlertMetric
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WebhookUsageAlertEventData")



@_attrs_define
class WebhookUsageAlertEventData:
    """ 
        Attributes:
            alert_id (UUID): The alert's id, as `GET /account/usage-alerts` lists it.
            metric (UsageAlertMetric): What a usage alert watches. `callSpendToday` is call charges today, without GST.
                `callSpendMonth` is call charges this month, without GST. `minutesMonth` is minutes of answered calls this
                month. `smsMonth` is messages sent this month. Days and months run on the Brisbane calendar our bill runs on.
                Only the call metrics can be limited to one trunk.
            trunk (None | str): The trunk's `sipUsername` when the alert is on one trunk. Null for the whole account.
            threshold (str): The alert's figure. For a spend metric it is dollars without GST ("50.00"). Otherwise it is a
                whole number of minutes or messages ("500"). Example: 50.00.
            value (str): The period's usage when the alert fired, in the same unit as `threshold`. Example: 52.40.
            period (str): The day (`YYYY-MM-DD`) or month (`YYYY-MM`) it fired for. Example: 2026-11-21.
            currency (None | str | Unset): `AUD` for a spend metric, null otherwise.
     """

    alert_id: UUID
    metric: UsageAlertMetric
    trunk: None | str
    threshold: str
    value: str
    period: str
    currency: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        alert_id = str(self.alert_id)

        metric: str = self.metric

        trunk: None | str
        trunk = self.trunk

        threshold = self.threshold

        value = self.value

        period = self.period

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "alertId": alert_id,
            "metric": metric,
            "trunk": trunk,
            "threshold": threshold,
            "value": value,
            "period": period,
        })
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alert_id = UUID(d.pop("alertId"))




        metric = check_usage_alert_metric(d.pop("metric"))




        def _parse_trunk(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trunk = _parse_trunk(d.pop("trunk"))


        threshold = d.pop("threshold")

        value = d.pop("value")

        period = d.pop("period")

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        webhook_usage_alert_event_data = cls(
            alert_id=alert_id,
            metric=metric,
            trunk=trunk,
            threshold=threshold,
            value=value,
            period=period,
            currency=currency,
        )


        webhook_usage_alert_event_data.additional_properties = d
        return webhook_usage_alert_event_data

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
