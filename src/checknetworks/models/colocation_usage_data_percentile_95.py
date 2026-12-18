from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ColocationUsageDataPercentile95")



@_attrs_define
class ColocationUsageDataPercentile95:
    """ The 95th percentile of 5-minute samples of throughput, over the days the service was live in the month up to the
    last day measured. Null figures when nothing has been measured.

        Attributes:
            measured_from (datetime.date | None): The first day it covers.
            measured_to (datetime.date | None): The last day it covers.
            in_mbps (float | None):  Example: 412.5.
            out_mbps (float | None):  Example: 88.25.
            coverage (float | None): The share of the 5-minute samples we hold, 0 to 1. Example: 1.
     """

    measured_from: datetime.date | None
    measured_to: datetime.date | None
    in_mbps: float | None
    out_mbps: float | None
    coverage: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        measured_from: None | str
        if isinstance(self.measured_from, datetime.date):
            measured_from = self.measured_from.isoformat()
        else:
            measured_from = self.measured_from

        measured_to: None | str
        if isinstance(self.measured_to, datetime.date):
            measured_to = self.measured_to.isoformat()
        else:
            measured_to = self.measured_to

        in_mbps: float | None
        in_mbps = self.in_mbps

        out_mbps: float | None
        out_mbps = self.out_mbps

        coverage: float | None
        coverage = self.coverage


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "measuredFrom": measured_from,
            "measuredTo": measured_to,
            "inMbps": in_mbps,
            "outMbps": out_mbps,
            "coverage": coverage,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_measured_from(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                measured_from_type_0 = datetime.date.fromisoformat(data)



                return measured_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        measured_from = _parse_measured_from(d.pop("measuredFrom"))


        def _parse_measured_to(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                measured_to_type_0 = datetime.date.fromisoformat(data)



                return measured_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        measured_to = _parse_measured_to(d.pop("measuredTo"))


        def _parse_in_mbps(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        in_mbps = _parse_in_mbps(d.pop("inMbps"))


        def _parse_out_mbps(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        out_mbps = _parse_out_mbps(d.pop("outMbps"))


        def _parse_coverage(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        coverage = _parse_coverage(d.pop("coverage"))


        colocation_usage_data_percentile_95 = cls(
            measured_from=measured_from,
            measured_to=measured_to,
            in_mbps=in_mbps,
            out_mbps=out_mbps,
            coverage=coverage,
        )


        colocation_usage_data_percentile_95.additional_properties = d
        return colocation_usage_data_percentile_95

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
