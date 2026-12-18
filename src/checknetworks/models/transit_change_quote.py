from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_change_quote_burst_policy import check_transit_change_quote_burst_policy
from ..models.transit_change_quote_burst_policy import TransitChangeQuoteBurstPolicy
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transit_change_quote_changes_item import TransitChangeQuoteChangesItem





T = TypeVar("T", bound="TransitChangeQuote")



@_attrs_define
class TransitChangeQuote:
    """ What raising an IP transit service's commit or burst would bill, before it is made: the new monthly charge beside
    the current one, and the pro rata charge for the rest of this month, from the same prices an order uses. A charge
    with no price for your account is null in all three of its fields: your account manager confirms it before it is
    billed.

        Attributes:
            service_number (str):  Example: IPT612021859279.
            commit_mbps (int): The committed rate the change ends on, in Mbps. Example: 1000.
            burst_policy (TransitChangeQuoteBurstPolicy):
            burst_limit_mbps (int | None): The burst limit the change ends on, in Mbps. Null for a service that does not
                burst.
            port_speed_mbps (int): The port, which the change keeps. Example: 10000.
            changes (list[TransitChangeQuoteChangesItem]): Each field the change moves, with its value before and after, as
                `service.changed` will send them.
            currency (str):  Example: AUD.
            current_monthly_ex_gst (None | str): What the service is charged a month now, the commit and the port, in
                dollars ex GST. Example: 250.00.
            current_monthly_gst (None | str):  Example: 25.00.
            current_monthly_inc_gst (None | str):  Example: 275.00.
            new_monthly_ex_gst (None | str): What it will be charged a month from today. Example: 500.00.
            new_monthly_gst (None | str):  Example: 50.00.
            new_monthly_inc_gst (None | str):  Example: 550.00.
            pro_rata_charge_ex_gst (None | str): The difference for the rest of this month, from `proRataFrom` to
                `proRataTo`, on your next invoice. Example: 83.34.
            pro_rata_charge_gst (None | str):  Example: 8.33.
            pro_rata_charge_inc_gst (None | str):  Example: 91.67.
            pro_rata_from (datetime.date): Today, Brisbane time, when the new charge starts.
            pro_rata_to (datetime.date): The last day of this month.
            burst_rate_per_mbps_ex_gst (None | str): For a service that will burst, each Mbps over the commit on the month's
                95th percentile, in dollars ex GST. Example: 0.60.
     """

    service_number: str
    commit_mbps: int
    burst_policy: TransitChangeQuoteBurstPolicy
    burst_limit_mbps: int | None
    port_speed_mbps: int
    changes: list[TransitChangeQuoteChangesItem]
    currency: str
    current_monthly_ex_gst: None | str
    current_monthly_gst: None | str
    current_monthly_inc_gst: None | str
    new_monthly_ex_gst: None | str
    new_monthly_gst: None | str
    new_monthly_inc_gst: None | str
    pro_rata_charge_ex_gst: None | str
    pro_rata_charge_gst: None | str
    pro_rata_charge_inc_gst: None | str
    pro_rata_from: datetime.date
    pro_rata_to: datetime.date
    burst_rate_per_mbps_ex_gst: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_change_quote_changes_item import TransitChangeQuoteChangesItem # noqa: PLC0415
        service_number = self.service_number

        commit_mbps = self.commit_mbps

        burst_policy: str = self.burst_policy

        burst_limit_mbps: int | None
        burst_limit_mbps = self.burst_limit_mbps

        port_speed_mbps = self.port_speed_mbps

        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)



        currency = self.currency

        current_monthly_ex_gst: None | str
        current_monthly_ex_gst = self.current_monthly_ex_gst

        current_monthly_gst: None | str
        current_monthly_gst = self.current_monthly_gst

        current_monthly_inc_gst: None | str
        current_monthly_inc_gst = self.current_monthly_inc_gst

        new_monthly_ex_gst: None | str
        new_monthly_ex_gst = self.new_monthly_ex_gst

        new_monthly_gst: None | str
        new_monthly_gst = self.new_monthly_gst

        new_monthly_inc_gst: None | str
        new_monthly_inc_gst = self.new_monthly_inc_gst

        pro_rata_charge_ex_gst: None | str
        pro_rata_charge_ex_gst = self.pro_rata_charge_ex_gst

        pro_rata_charge_gst: None | str
        pro_rata_charge_gst = self.pro_rata_charge_gst

        pro_rata_charge_inc_gst: None | str
        pro_rata_charge_inc_gst = self.pro_rata_charge_inc_gst

        pro_rata_from = self.pro_rata_from.isoformat()

        pro_rata_to = self.pro_rata_to.isoformat()

        burst_rate_per_mbps_ex_gst: None | str
        burst_rate_per_mbps_ex_gst = self.burst_rate_per_mbps_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "commitMbps": commit_mbps,
            "burstPolicy": burst_policy,
            "burstLimitMbps": burst_limit_mbps,
            "portSpeedMbps": port_speed_mbps,
            "changes": changes,
            "currency": currency,
            "currentMonthlyExGst": current_monthly_ex_gst,
            "currentMonthlyGst": current_monthly_gst,
            "currentMonthlyIncGst": current_monthly_inc_gst,
            "newMonthlyExGst": new_monthly_ex_gst,
            "newMonthlyGst": new_monthly_gst,
            "newMonthlyIncGst": new_monthly_inc_gst,
            "proRataChargeExGst": pro_rata_charge_ex_gst,
            "proRataChargeGst": pro_rata_charge_gst,
            "proRataChargeIncGst": pro_rata_charge_inc_gst,
            "proRataFrom": pro_rata_from,
            "proRataTo": pro_rata_to,
            "burstRatePerMbpsExGst": burst_rate_per_mbps_ex_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_change_quote_changes_item import TransitChangeQuoteChangesItem # noqa: PLC0415
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        commit_mbps = d.pop("commitMbps")

        burst_policy = check_transit_change_quote_burst_policy(d.pop("burstPolicy"))




        def _parse_burst_limit_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        burst_limit_mbps = _parse_burst_limit_mbps(d.pop("burstLimitMbps"))


        port_speed_mbps = d.pop("portSpeedMbps")

        changes = []
        _changes = d.pop("changes")
        for changes_item_data in (_changes):
            changes_item = TransitChangeQuoteChangesItem.from_dict(changes_item_data)



            changes.append(changes_item)


        currency = d.pop("currency")

        def _parse_current_monthly_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_monthly_ex_gst = _parse_current_monthly_ex_gst(d.pop("currentMonthlyExGst"))


        def _parse_current_monthly_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_monthly_gst = _parse_current_monthly_gst(d.pop("currentMonthlyGst"))


        def _parse_current_monthly_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_monthly_inc_gst = _parse_current_monthly_inc_gst(d.pop("currentMonthlyIncGst"))


        def _parse_new_monthly_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_monthly_ex_gst = _parse_new_monthly_ex_gst(d.pop("newMonthlyExGst"))


        def _parse_new_monthly_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_monthly_gst = _parse_new_monthly_gst(d.pop("newMonthlyGst"))


        def _parse_new_monthly_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_monthly_inc_gst = _parse_new_monthly_inc_gst(d.pop("newMonthlyIncGst"))


        def _parse_pro_rata_charge_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pro_rata_charge_ex_gst = _parse_pro_rata_charge_ex_gst(d.pop("proRataChargeExGst"))


        def _parse_pro_rata_charge_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pro_rata_charge_gst = _parse_pro_rata_charge_gst(d.pop("proRataChargeGst"))


        def _parse_pro_rata_charge_inc_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pro_rata_charge_inc_gst = _parse_pro_rata_charge_inc_gst(d.pop("proRataChargeIncGst"))


        pro_rata_from = datetime.date.fromisoformat(d.pop("proRataFrom"))




        pro_rata_to = datetime.date.fromisoformat(d.pop("proRataTo"))




        def _parse_burst_rate_per_mbps_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        burst_rate_per_mbps_ex_gst = _parse_burst_rate_per_mbps_ex_gst(d.pop("burstRatePerMbpsExGst"))


        transit_change_quote = cls(
            service_number=service_number,
            commit_mbps=commit_mbps,
            burst_policy=burst_policy,
            burst_limit_mbps=burst_limit_mbps,
            port_speed_mbps=port_speed_mbps,
            changes=changes,
            currency=currency,
            current_monthly_ex_gst=current_monthly_ex_gst,
            current_monthly_gst=current_monthly_gst,
            current_monthly_inc_gst=current_monthly_inc_gst,
            new_monthly_ex_gst=new_monthly_ex_gst,
            new_monthly_gst=new_monthly_gst,
            new_monthly_inc_gst=new_monthly_inc_gst,
            pro_rata_charge_ex_gst=pro_rata_charge_ex_gst,
            pro_rata_charge_gst=pro_rata_charge_gst,
            pro_rata_charge_inc_gst=pro_rata_charge_inc_gst,
            pro_rata_from=pro_rata_from,
            pro_rata_to=pro_rata_to,
            burst_rate_per_mbps_ex_gst=burst_rate_per_mbps_ex_gst,
        )


        transit_change_quote.additional_properties = d
        return transit_change_quote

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
