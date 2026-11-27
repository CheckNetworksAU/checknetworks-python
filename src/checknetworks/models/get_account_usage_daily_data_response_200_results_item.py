from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="GetAccountUsageDailyDataResponse200ResultsItem")



@_attrs_define
class GetAccountUsageDailyDataResponse200ResultsItem:
    """ 
        Attributes:
            date (datetime.date):
            down_bytes (int): Bytes sent to your services.
            up_bytes (int): Bytes sent from your services.
            total_bytes (int):
     """

    date: datetime.date
    down_bytes: int
    up_bytes: int
    total_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        date = self.date.isoformat()

        down_bytes = self.down_bytes

        up_bytes = self.up_bytes

        total_bytes = self.total_bytes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "date": date,
            "downBytes": down_bytes,
            "upBytes": up_bytes,
            "totalBytes": total_bytes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))




        down_bytes = d.pop("downBytes")

        up_bytes = d.pop("upBytes")

        total_bytes = d.pop("totalBytes")

        get_account_usage_daily_data_response_200_results_item = cls(
            date=date,
            down_bytes=down_bytes,
            up_bytes=up_bytes,
            total_bytes=total_bytes,
        )


        get_account_usage_daily_data_response_200_results_item.additional_properties = d
        return get_account_usage_daily_data_response_200_results_item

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
