from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.colocation_usage_data_days_item import ColocationUsageDataDaysItem
  from ..models.colocation_usage_data_percentile_95 import ColocationUsageDataPercentile95





T = TypeVar("T", bound="ColocationUsageData")



@_attrs_define
class ColocationUsageData:
    """ Data use on the service's included transit.

        Attributes:
            bytes_in (int): Bytes to your rack across the days measured. Example: 1560000000000.
            bytes_out (int): Bytes from your rack across the days measured. Example: 210000000000.
            percentile95 (ColocationUsageDataPercentile95): The 95th percentile of 5-minute samples of throughput, over the
                days the service was live in the month up to the last day measured. Null figures when nothing has been measured.
            days (list[ColocationUsageDataDaysItem]): Each day measured, oldest first. A day not measured is left out.
     """

    bytes_in: int
    bytes_out: int
    percentile95: ColocationUsageDataPercentile95
    days: list[ColocationUsageDataDaysItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.colocation_usage_data_days_item import ColocationUsageDataDaysItem # noqa: PLC0415
        from ..models.colocation_usage_data_percentile_95 import ColocationUsageDataPercentile95 # noqa: PLC0415
        bytes_in = self.bytes_in

        bytes_out = self.bytes_out

        percentile95 = self.percentile95.to_dict()

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "bytesIn": bytes_in,
            "bytesOut": bytes_out,
            "percentile95": percentile95,
            "days": days,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.colocation_usage_data_days_item import ColocationUsageDataDaysItem # noqa: PLC0415
        from ..models.colocation_usage_data_percentile_95 import ColocationUsageDataPercentile95 # noqa: PLC0415
        d = dict(src_dict)
        bytes_in = d.pop("bytesIn")

        bytes_out = d.pop("bytesOut")

        percentile95 = ColocationUsageDataPercentile95.from_dict(d.pop("percentile95"))




        days = []
        _days = d.pop("days")
        for days_item_data in (_days):
            days_item = ColocationUsageDataDaysItem.from_dict(days_item_data)



            days.append(days_item)


        colocation_usage_data = cls(
            bytes_in=bytes_in,
            bytes_out=bytes_out,
            percentile95=percentile95,
            days=days,
        )


        colocation_usage_data.additional_properties = d
        return colocation_usage_data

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
