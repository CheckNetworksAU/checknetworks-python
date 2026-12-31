from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.end_user_spend_tiers_reached_item import check_end_user_spend_tiers_reached_item
from ..models.end_user_spend_tiers_reached_item import EndUserSpendTiersReachedItem
from ..models.webhook_end_user_spend_event_data_tier import check_webhook_end_user_spend_event_data_tier
from ..models.webhook_end_user_spend_event_data_tier import WebhookEndUserSpendEventDataTier
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="WebhookEndUserSpendEventData")



@_attrs_define
class WebhookEndUserSpendEventData:
    """ 
        Attributes:
            end_user (str): The end user's number. Example: SA123456.
            month (str): The month `periodStart` is in. Example: 2026-11.
            limit (str): The monthly spend limit, in dollars, GST-inclusive. Example: 100.00.
            spent_ex_gst (str): Spent so far this period without GST, in dollars. Example: 77.27.
            spent_gst (str):  Example: 7.73.
            spent_inc_gst (str): Spent so far with GST. We compare this figure with `limit`. Example: 85.00.
            currency (str):  Example: AUD.
            percent (int): Whole per cent of the limit spent, rounded down. Example: 85.
            tiers_reached (list[EndUserSpendTiersReachedItem]): The alert tiers (50, 85 and 100 per cent) reached this
                period. Example: [50, 85].
            usage_excluded (bool): Some usage has no price yet, such as a call to a number your prices don't cover, and is
                not in the amount spent.
            worked_out_at (datetime.datetime): When we worked out the amount spent. We do it every hour. Example:
                2026-11-20T09:10:00+10:00.
            tier (WebhookEndUserSpendEventDataTier): The tier this event is for. Each is sent once a billing period.
            period_start (datetime.date | Unset): The first day of their billing period, in the time zone they are billed
                in. Example: 2026-11-01.
            period_end (datetime.date | Unset): The last day of their billing period. Example: 2026-11-30.
            end_user_name (str | Unset):  Example: Jane Citizen.
     """

    end_user: str
    month: str
    limit: str
    spent_ex_gst: str
    spent_gst: str
    spent_inc_gst: str
    currency: str
    percent: int
    tiers_reached: list[EndUserSpendTiersReachedItem]
    usage_excluded: bool
    worked_out_at: datetime.datetime
    tier: WebhookEndUserSpendEventDataTier
    period_start: datetime.date | Unset = UNSET
    period_end: datetime.date | Unset = UNSET
    end_user_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user = self.end_user

        month = self.month

        limit = self.limit

        spent_ex_gst = self.spent_ex_gst

        spent_gst = self.spent_gst

        spent_inc_gst = self.spent_inc_gst

        currency = self.currency

        percent = self.percent

        tiers_reached = []
        for tiers_reached_item_data in self.tiers_reached:
            tiers_reached_item: int = tiers_reached_item_data
            tiers_reached.append(tiers_reached_item)



        usage_excluded = self.usage_excluded

        worked_out_at = self.worked_out_at.isoformat()

        tier: int = self.tier

        period_start: str | Unset = UNSET
        if not isinstance(self.period_start, Unset):
            period_start = self.period_start.isoformat()

        period_end: str | Unset = UNSET
        if not isinstance(self.period_end, Unset):
            period_end = self.period_end.isoformat()

        end_user_name = self.end_user_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUser": end_user,
            "month": month,
            "limit": limit,
            "spentExGst": spent_ex_gst,
            "spentGst": spent_gst,
            "spentIncGst": spent_inc_gst,
            "currency": currency,
            "percent": percent,
            "tiersReached": tiers_reached,
            "usageExcluded": usage_excluded,
            "workedOutAt": worked_out_at,
            "tier": tier,
        })
        if period_start is not UNSET:
            field_dict["periodStart"] = period_start
        if period_end is not UNSET:
            field_dict["periodEnd"] = period_end
        if end_user_name is not UNSET:
            field_dict["endUserName"] = end_user_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_user = d.pop("endUser")

        month = d.pop("month")

        limit = d.pop("limit")

        spent_ex_gst = d.pop("spentExGst")

        spent_gst = d.pop("spentGst")

        spent_inc_gst = d.pop("spentIncGst")

        currency = d.pop("currency")

        percent = d.pop("percent")

        tiers_reached = []
        _tiers_reached = d.pop("tiersReached")
        for tiers_reached_item_data in (_tiers_reached):
            tiers_reached_item = check_end_user_spend_tiers_reached_item(tiers_reached_item_data)



            tiers_reached.append(tiers_reached_item)


        usage_excluded = d.pop("usageExcluded")

        worked_out_at = datetime.datetime.fromisoformat(d.pop("workedOutAt"))




        tier = check_webhook_end_user_spend_event_data_tier(d.pop("tier"))




        _period_start = d.pop("periodStart", UNSET)
        period_start: datetime.date | Unset
        if isinstance(_period_start,  Unset):
            period_start = UNSET
        else:
            period_start = datetime.date.fromisoformat(_period_start)




        _period_end = d.pop("periodEnd", UNSET)
        period_end: datetime.date | Unset
        if isinstance(_period_end,  Unset):
            period_end = UNSET
        else:
            period_end = datetime.date.fromisoformat(_period_end)




        end_user_name = d.pop("endUserName", UNSET)

        webhook_end_user_spend_event_data = cls(
            end_user=end_user,
            month=month,
            limit=limit,
            spent_ex_gst=spent_ex_gst,
            spent_gst=spent_gst,
            spent_inc_gst=spent_inc_gst,
            currency=currency,
            percent=percent,
            tiers_reached=tiers_reached,
            usage_excluded=usage_excluded,
            worked_out_at=worked_out_at,
            tier=tier,
            period_start=period_start,
            period_end=period_end,
            end_user_name=end_user_name,
        )


        webhook_end_user_spend_event_data.additional_properties = d
        return webhook_end_user_spend_event_data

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
