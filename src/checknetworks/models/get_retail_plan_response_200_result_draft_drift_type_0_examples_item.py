from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem")



@_attrs_define
class GetRetailPlanResponse200ResultDraftDriftType0ExamplesItem:
    """ 
        Attributes:
            prefix (str | Unset):
            name (str | Unset):
            severity (str | Unset):
            per_minute_ex_gst (str | Unset): The draft's per-minute rate, ex-GST.
            buy_per_minute_ex_gst (None | str | Unset): The deck's buy rate per minute, ex-GST.
     """

    prefix: str | Unset = UNSET
    name: str | Unset = UNSET
    severity: str | Unset = UNSET
    per_minute_ex_gst: str | Unset = UNSET
    buy_per_minute_ex_gst: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        prefix = self.prefix

        name = self.name

        severity = self.severity

        per_minute_ex_gst = self.per_minute_ex_gst

        buy_per_minute_ex_gst: None | str | Unset
        if isinstance(self.buy_per_minute_ex_gst, Unset):
            buy_per_minute_ex_gst = UNSET
        else:
            buy_per_minute_ex_gst = self.buy_per_minute_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if name is not UNSET:
            field_dict["name"] = name
        if severity is not UNSET:
            field_dict["severity"] = severity
        if per_minute_ex_gst is not UNSET:
            field_dict["perMinuteExGst"] = per_minute_ex_gst
        if buy_per_minute_ex_gst is not UNSET:
            field_dict["buyPerMinuteExGst"] = buy_per_minute_ex_gst

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prefix = d.pop("prefix", UNSET)

        name = d.pop("name", UNSET)

        severity = d.pop("severity", UNSET)

        per_minute_ex_gst = d.pop("perMinuteExGst", UNSET)

        def _parse_buy_per_minute_ex_gst(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buy_per_minute_ex_gst = _parse_buy_per_minute_ex_gst(d.pop("buyPerMinuteExGst", UNSET))


        get_retail_plan_response_200_result_draft_drift_type_0_examples_item = cls(
            prefix=prefix,
            name=name,
            severity=severity,
            per_minute_ex_gst=per_minute_ex_gst,
            buy_per_minute_ex_gst=buy_per_minute_ex_gst,
        )


        get_retail_plan_response_200_result_draft_drift_type_0_examples_item.additional_properties = d
        return get_retail_plan_response_200_result_draft_drift_type_0_examples_item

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
