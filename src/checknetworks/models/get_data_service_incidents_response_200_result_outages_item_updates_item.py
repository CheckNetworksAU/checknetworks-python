from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem")



@_attrs_define
class GetDataServiceIncidentsResponse200ResultOutagesItemUpdatesItem:
    """ 
        Attributes:
            at (datetime.datetime): When the update was posted. Example: 2026-11-24T03:15:00+00:00.
            text (str):  Example: A technician is on site replacing the faulty card..
     """

    at: datetime.datetime
    text: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        text = self.text


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "at": at,
            "text": text,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))




        text = d.pop("text")

        get_data_service_incidents_response_200_result_outages_item_updates_item = cls(
            at=at,
            text=text,
        )


        get_data_service_incidents_response_200_result_outages_item_updates_item.additional_properties = d
        return get_data_service_incidents_response_200_result_outages_item_updates_item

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
