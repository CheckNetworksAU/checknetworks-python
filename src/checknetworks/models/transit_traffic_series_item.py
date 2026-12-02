from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="TransitTrafficSeriesItem")



@_attrs_define
class TransitTrafficSeriesItem:
    """ 
        Attributes:
            at (datetime.datetime):
            in_mbps (float | None):
            out_mbps (float | None):
     """

    at: datetime.datetime
    in_mbps: float | None
    out_mbps: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        in_mbps: float | None
        in_mbps = self.in_mbps

        out_mbps: float | None
        out_mbps = self.out_mbps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "at": at,
            "inMbps": in_mbps,
            "outMbps": out_mbps,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))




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


        transit_traffic_series_item = cls(
            at=at,
            in_mbps=in_mbps,
            out_mbps=out_mbps,
        )


        transit_traffic_series_item.additional_properties = d
        return transit_traffic_series_item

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
