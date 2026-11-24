from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ListAccountReportsResponse200ResultsItem")



@_attrs_define
class ListAccountReportsResponse200ResultsItem:
    """ 
        Attributes:
            key (str): The report's key, for Get Report. Example: mrr.
            label (str):  Example: Recurring Revenue (MRR).
            takes_period (bool): Whether the report reads `from` and `to`.
     """

    key: str
    label: str
    takes_period: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        key = self.key

        label = self.label

        takes_period = self.takes_period


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "key": key,
            "label": label,
            "takesPeriod": takes_period,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        label = d.pop("label")

        takes_period = d.pop("takesPeriod")

        list_account_reports_response_200_results_item = cls(
            key=key,
            label=label,
            takes_period=takes_period,
        )


        list_account_reports_response_200_results_item.additional_properties = d
        return list_account_reports_response_200_results_item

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
