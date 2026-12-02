from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_traffic_burst_policy import check_transit_traffic_burst_policy
from ..models.transit_traffic_burst_policy import TransitTrafficBurstPolicy
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transit_traffic_percentile_95 import TransitTrafficPercentile95
  from ..models.transit_traffic_series_item import TransitTrafficSeriesItem





T = TypeVar("T", bound="TransitTraffic")



@_attrs_define
class TransitTraffic:
    """ One month's traffic on an IP transit service: hourly averages in and out, and the 95th percentile a burstable
    service is billed on. A missing figure is null, never zero.

        Attributes:
            service_number (str):  Example: IPT612021859279.
            period (str):  Example: 2026-11.
            from_ (datetime.datetime): The start of the month, Brisbane time, as bills count it.
            to (datetime.datetime): The end of the month, Brisbane time.
            commit_mbps (int):
            burst_policy (TransitTrafficBurstPolicy):
            burst_limit_mbps (int | None):
            percentile95 (TransitTrafficPercentile95): The 95th percentile of 5-minute samples over the whole days the
                service was live in the month, up to now. It is measured as the month is billed. The higher of in and out is
                billed, held to the burst limit. For the current month it is the figure so far.
            series (list[TransitTrafficSeriesItem]): Hourly averages across the month, up to now.
     """

    service_number: str
    period: str
    from_: datetime.datetime
    to: datetime.datetime
    commit_mbps: int
    burst_policy: TransitTrafficBurstPolicy
    burst_limit_mbps: int | None
    percentile95: TransitTrafficPercentile95
    series: list[TransitTrafficSeriesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_traffic_percentile_95 import TransitTrafficPercentile95 # noqa: PLC0415
        from ..models.transit_traffic_series_item import TransitTrafficSeriesItem # noqa: PLC0415
        service_number = self.service_number

        period = self.period

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        commit_mbps = self.commit_mbps

        burst_policy: str = self.burst_policy

        burst_limit_mbps: int | None
        burst_limit_mbps = self.burst_limit_mbps

        percentile95 = self.percentile95.to_dict()

        series = []
        for series_item_data in self.series:
            series_item = series_item_data.to_dict()
            series.append(series_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "period": period,
            "from": from_,
            "to": to,
            "commitMbps": commit_mbps,
            "burstPolicy": burst_policy,
            "burstLimitMbps": burst_limit_mbps,
            "percentile95": percentile95,
            "series": series,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_traffic_percentile_95 import TransitTrafficPercentile95 # noqa: PLC0415
        from ..models.transit_traffic_series_item import TransitTrafficSeriesItem # noqa: PLC0415
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        period = d.pop("period")

        from_ = datetime.datetime.fromisoformat(d.pop("from"))




        to = datetime.datetime.fromisoformat(d.pop("to"))




        commit_mbps = d.pop("commitMbps")

        burst_policy = check_transit_traffic_burst_policy(d.pop("burstPolicy"))




        def _parse_burst_limit_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        burst_limit_mbps = _parse_burst_limit_mbps(d.pop("burstLimitMbps"))


        percentile95 = TransitTrafficPercentile95.from_dict(d.pop("percentile95"))




        series = []
        _series = d.pop("series")
        for series_item_data in (_series):
            series_item = TransitTrafficSeriesItem.from_dict(series_item_data)



            series.append(series_item)


        transit_traffic = cls(
            service_number=service_number,
            period=period,
            from_=from_,
            to=to,
            commit_mbps=commit_mbps,
            burst_policy=burst_policy,
            burst_limit_mbps=burst_limit_mbps,
            percentile95=percentile95,
            series=series,
        )


        transit_traffic.additional_properties = d
        return transit_traffic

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
