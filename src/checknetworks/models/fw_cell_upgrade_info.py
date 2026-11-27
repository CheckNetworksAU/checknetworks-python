from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="FWCellUpgradeInfo")



@_attrs_define
class FWCellUpgradeInfo:
    """ 
        Attributes:
            forecast_date (str | Unset): Forecast date on which nbn is likely to undertake the physical/technical upgrade to
                the Cell.
            priority_forecast_date (str | Unset): Forecast date that the Wireless Network cell is expected to become a
                Priority Upgrade Cell during the next six months.
            comments (str | Unset): Comments are provided when no forecast upgrade date is provided.
     """

    forecast_date: str | Unset = UNSET
    priority_forecast_date: str | Unset = UNSET
    comments: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        forecast_date = self.forecast_date

        priority_forecast_date = self.priority_forecast_date

        comments = self.comments


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if forecast_date is not UNSET:
            field_dict["forecastDate"] = forecast_date
        if priority_forecast_date is not UNSET:
            field_dict["priorityForecastDate"] = priority_forecast_date
        if comments is not UNSET:
            field_dict["comments"] = comments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        forecast_date = d.pop("forecastDate", UNSET)

        priority_forecast_date = d.pop("priorityForecastDate", UNSET)

        comments = d.pop("comments", UNSET)

        fw_cell_upgrade_info = cls(
            forecast_date=forecast_date,
            priority_forecast_date=priority_forecast_date,
            comments=comments,
        )


        fw_cell_upgrade_info.additional_properties = d
        return fw_cell_upgrade_info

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
