from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_account_usage_by_end_user_response_200_results_item import GetAccountUsageByEndUserResponse200ResultsItem





T = TypeVar("T", bound="GetAccountUsageByEndUserResponse200")



@_attrs_define
class GetAccountUsageByEndUserResponse200:
    """ 
        Attributes:
            month (str):  Example: 2026-11.
            period_start (datetime.date):
            period_end (datetime.date):
            days_total (int):
            days_remaining (int):
            as_at (datetime.datetime | None): When the month's call figures were last worked out, in UTC. They are refreshed
                every 15 minutes. `null` when the month has no calls. Example: 2026-11-15T01:45:00+00:00.
            currency (str):  Example: AUD.
            results (list[GetAccountUsageByEndUserResponse200ResultsItem]):
     """

    month: str
    period_start: datetime.date
    period_end: datetime.date
    days_total: int
    days_remaining: int
    as_at: datetime.datetime | None
    currency: str
    results: list[GetAccountUsageByEndUserResponse200ResultsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_usage_by_end_user_response_200_results_item import GetAccountUsageByEndUserResponse200ResultsItem # noqa: PLC0415
        month = self.month

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        days_total = self.days_total

        days_remaining = self.days_remaining

        as_at: None | str
        if isinstance(self.as_at, datetime.datetime):
            as_at = self.as_at.isoformat()
        else:
            as_at = self.as_at

        currency = self.currency

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "month": month,
            "periodStart": period_start,
            "periodEnd": period_end,
            "daysTotal": days_total,
            "daysRemaining": days_remaining,
            "asAt": as_at,
            "currency": currency,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_usage_by_end_user_response_200_results_item import GetAccountUsageByEndUserResponse200ResultsItem # noqa: PLC0415
        d = dict(src_dict)
        month = d.pop("month")

        period_start = datetime.date.fromisoformat(d.pop("periodStart"))




        period_end = datetime.date.fromisoformat(d.pop("periodEnd"))




        days_total = d.pop("daysTotal")

        days_remaining = d.pop("daysRemaining")

        def _parse_as_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                as_at_type_0 = datetime.datetime.fromisoformat(data)



                return as_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        as_at = _parse_as_at(d.pop("asAt"))


        currency = d.pop("currency")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = GetAccountUsageByEndUserResponse200ResultsItem.from_dict(results_item_data)



            results.append(results_item)


        get_account_usage_by_end_user_response_200 = cls(
            month=month,
            period_start=period_start,
            period_end=period_end,
            days_total=days_total,
            days_remaining=days_remaining,
            as_at=as_at,
            currency=currency,
            results=results,
        )


        get_account_usage_by_end_user_response_200.additional_properties = d
        return get_account_usage_by_end_user_response_200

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
