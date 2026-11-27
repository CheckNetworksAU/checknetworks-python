from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetFaxPlanResponse200ResultThisMonth")



@_attrs_define
class GetFaxPlanResponse200ResultThisMonth:
    """ 
        Attributes:
            pages_charged (int | Unset): Pages sent this month that are charged per page.
            pages_included (int | Unset): Pages sent this month that the plan includes.
     """

    pages_charged: int | Unset = UNSET
    pages_included: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        pages_charged = self.pages_charged

        pages_included = self.pages_included


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if pages_charged is not UNSET:
            field_dict["pagesCharged"] = pages_charged
        if pages_included is not UNSET:
            field_dict["pagesIncluded"] = pages_included

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pages_charged = d.pop("pagesCharged", UNSET)

        pages_included = d.pop("pagesIncluded", UNSET)

        get_fax_plan_response_200_result_this_month = cls(
            pages_charged=pages_charged,
            pages_included=pages_included,
        )


        get_fax_plan_response_200_result_this_month.additional_properties = d
        return get_fax_plan_response_200_result_this_month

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
