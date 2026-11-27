from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_usage_threshold_event_data_percent import check_webhook_usage_threshold_event_data_percent
from ..models.webhook_usage_threshold_event_data_percent import WebhookUsageThresholdEventDataPercent
from typing import cast






T = TypeVar("T", bound="WebhookUsageThresholdEventData")



@_attrs_define
class WebhookUsageThresholdEventData:
    """ 
        Attributes:
            service_id (None | str): The data service's id, as the service events name it.
            end_user (None | str): The end user's number.
            percent (WebhookUsageThresholdEventDataPercent): The level crossed.
            used_bytes (int): Data used this month when it was crossed.
            allowance_bytes (int):
            billing_month (str): The allowance month, `YYYY-MM`, on your account's calendar. Example: 2026-11.
     """

    service_id: None | str
    end_user: None | str
    percent: WebhookUsageThresholdEventDataPercent
    used_bytes: int
    allowance_bytes: int
    billing_month: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_id: None | str
        service_id = self.service_id

        end_user: None | str
        end_user = self.end_user

        percent: int = self.percent

        used_bytes = self.used_bytes

        allowance_bytes = self.allowance_bytes

        billing_month = self.billing_month


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "endUser": end_user,
            "percent": percent,
            "usedBytes": used_bytes,
            "allowanceBytes": allowance_bytes,
            "billingMonth": billing_month,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_service_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_id = _parse_service_id(d.pop("serviceId"))


        def _parse_end_user(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_user = _parse_end_user(d.pop("endUser"))


        percent = check_webhook_usage_threshold_event_data_percent(d.pop("percent"))




        used_bytes = d.pop("usedBytes")

        allowance_bytes = d.pop("allowanceBytes")

        billing_month = d.pop("billingMonth")

        webhook_usage_threshold_event_data = cls(
            service_id=service_id,
            end_user=end_user,
            percent=percent,
            used_bytes=used_bytes,
            allowance_bytes=allowance_bytes,
            billing_month=billing_month,
        )


        webhook_usage_threshold_event_data.additional_properties = d
        return webhook_usage_threshold_event_data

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
