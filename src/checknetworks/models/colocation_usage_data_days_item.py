from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ColocationUsageDataDaysItem")



@_attrs_define
class ColocationUsageDataDaysItem:
    """ 
        Attributes:
            date (datetime.date):  Example: 2026-11-01.
            bytes_in (int):  Example: 52000000000.
            bytes_out (int):  Example: 7000000000.
     """

    date: datetime.date
    bytes_in: int
    bytes_out: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        bytes_in = self.bytes_in

        bytes_out = self.bytes_out


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "date": date,
            "bytesIn": bytes_in,
            "bytesOut": bytes_out,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))




        bytes_in = d.pop("bytesIn")

        bytes_out = d.pop("bytesOut")

        colocation_usage_data_days_item = cls(
            date=date,
            bytes_in=bytes_in,
            bytes_out=bytes_out,
        )


        colocation_usage_data_days_item.additional_properties = d
        return colocation_usage_data_days_item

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
