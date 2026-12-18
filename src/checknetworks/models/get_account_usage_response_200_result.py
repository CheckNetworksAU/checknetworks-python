from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_account_usage_response_200_result_groups_item import GetAccountUsageResponse200ResultGroupsItem
  from ..models.get_account_usage_response_200_result_units import GetAccountUsageResponse200ResultUnits





T = TypeVar("T", bound="GetAccountUsageResponse200Result")



@_attrs_define
class GetAccountUsageResponse200Result:
    """ 
        Attributes:
            month (str): The month, as `YYYY-MM`. Example: 2026-11.
            period_start (datetime.date):  Example: 2026-11-01.
            period_end (datetime.date):  Example: 2026-11-30.
            days_total (int):  Example: 30.
            days_remaining (int): Days of the month left after today. `0` for a past month. Example: 9.
            as_at (datetime.datetime | None): When the month's call figures were last worked out, in UTC. They are refreshed
                every 15 minutes. `null` when the month has no calls. Example: 2026-11-15T01:45:00+00:00.
            currency (str):  Example: AUD.
            groups (list[GetAccountUsageResponse200ResultGroupsItem]): The charges, by the group the bill puts them in.
                Groups with nothing in them are left out.
            total_ex_gst (str):  Example: 250.00.
            total_gst (str):  Example: 25.00.
            total_inc_gst (str):  Example: 275.00.
            units (GetAccountUsageResponse200ResultUnits):
     """

    month: str
    period_start: datetime.date
    period_end: datetime.date
    days_total: int
    days_remaining: int
    as_at: datetime.datetime | None
    currency: str
    groups: list[GetAccountUsageResponse200ResultGroupsItem]
    total_ex_gst: str
    total_gst: str
    total_inc_gst: str
    units: GetAccountUsageResponse200ResultUnits
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_usage_response_200_result_groups_item import GetAccountUsageResponse200ResultGroupsItem # noqa: PLC0415
        from ..models.get_account_usage_response_200_result_units import GetAccountUsageResponse200ResultUnits # noqa: PLC0415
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

        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)



        total_ex_gst = self.total_ex_gst

        total_gst = self.total_gst

        total_inc_gst = self.total_inc_gst

        units = self.units.to_dict()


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
            "groups": groups,
            "totalExGst": total_ex_gst,
            "totalGst": total_gst,
            "totalIncGst": total_inc_gst,
            "units": units,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_usage_response_200_result_groups_item import GetAccountUsageResponse200ResultGroupsItem # noqa: PLC0415
        from ..models.get_account_usage_response_200_result_units import GetAccountUsageResponse200ResultUnits # noqa: PLC0415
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

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in (_groups):
            groups_item = GetAccountUsageResponse200ResultGroupsItem.from_dict(groups_item_data)



            groups.append(groups_item)


        total_ex_gst = d.pop("totalExGst")

        total_gst = d.pop("totalGst")

        total_inc_gst = d.pop("totalIncGst")

        units = GetAccountUsageResponse200ResultUnits.from_dict(d.pop("units"))




        get_account_usage_response_200_result = cls(
            month=month,
            period_start=period_start,
            period_end=period_end,
            days_total=days_total,
            days_remaining=days_remaining,
            as_at=as_at,
            currency=currency,
            groups=groups,
            total_ex_gst=total_ex_gst,
            total_gst=total_gst,
            total_inc_gst=total_inc_gst,
            units=units,
        )


        get_account_usage_response_200_result.additional_properties = d
        return get_account_usage_response_200_result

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
