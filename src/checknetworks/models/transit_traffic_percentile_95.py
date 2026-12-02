from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="TransitTrafficPercentile95")



@_attrs_define
class TransitTrafficPercentile95:
    """ The 95th percentile of 5-minute samples over the whole days the service was live in the month, up to now. It is
    measured as the month is billed. The higher of in and out is billed, held to the burst limit. For the current month
    it is the figure so far.

        Attributes:
            measured_from (datetime.datetime | None): The start of the samples, or null when the service was not live in the
                month.
            measured_to (datetime.datetime | None):
            in_mbps (float | None):
            out_mbps (float | None):
            billed_mbps (float | None): The higher of in and out, held to the burst limit.
            overage_mbps (float | None): How far `billedMbps` is above the commit, which is billed at the offering's burst
                rate. Null on a commit-only service.
     """

    measured_from: datetime.datetime | None
    measured_to: datetime.datetime | None
    in_mbps: float | None
    out_mbps: float | None
    billed_mbps: float | None
    overage_mbps: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        measured_from: None | str
        if isinstance(self.measured_from, datetime.datetime):
            measured_from = self.measured_from.isoformat()
        else:
            measured_from = self.measured_from

        measured_to: None | str
        if isinstance(self.measured_to, datetime.datetime):
            measured_to = self.measured_to.isoformat()
        else:
            measured_to = self.measured_to

        in_mbps: float | None
        in_mbps = self.in_mbps

        out_mbps: float | None
        out_mbps = self.out_mbps

        billed_mbps: float | None
        billed_mbps = self.billed_mbps

        overage_mbps: float | None
        overage_mbps = self.overage_mbps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "measuredFrom": measured_from,
            "measuredTo": measured_to,
            "inMbps": in_mbps,
            "outMbps": out_mbps,
            "billedMbps": billed_mbps,
            "overageMbps": overage_mbps,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_measured_from(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                measured_from_type_0 = datetime.datetime.fromisoformat(data)



                return measured_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        measured_from = _parse_measured_from(d.pop("measuredFrom"))


        def _parse_measured_to(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                measured_to_type_0 = datetime.datetime.fromisoformat(data)



                return measured_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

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


        def _parse_billed_mbps(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        billed_mbps = _parse_billed_mbps(d.pop("billedMbps"))


        def _parse_overage_mbps(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        overage_mbps = _parse_overage_mbps(d.pop("overageMbps"))


        transit_traffic_percentile_95 = cls(
            measured_from=measured_from,
            measured_to=measured_to,
            in_mbps=in_mbps,
            out_mbps=out_mbps,
            billed_mbps=billed_mbps,
            overage_mbps=overage_mbps,
        )


        transit_traffic_percentile_95.additional_properties = d
        return transit_traffic_percentile_95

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
