from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="EndUserAgreementComparisonType0")



@_attrs_define
class EndUserAgreementComparisonType0:
    """ 
        Attributes:
            current_plan (None | str):
            new_plan (None | str):
            features (list[str]): What the new plan has that theirs lacked.
            spend_tools (list[str]): How they can watch their spend.
            provider_lines (list[str]): Your own lines, from End-User Changes in your Retail Settings.
     """

    current_plan: None | str
    new_plan: None | str
    features: list[str]
    spend_tools: list[str]
    provider_lines: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        current_plan: None | str
        current_plan = self.current_plan

        new_plan: None | str
        new_plan = self.new_plan

        features = self.features



        spend_tools = self.spend_tools



        provider_lines = self.provider_lines




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "currentPlan": current_plan,
            "newPlan": new_plan,
            "features": features,
            "spendTools": spend_tools,
            "providerLines": provider_lines,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_current_plan(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current_plan = _parse_current_plan(d.pop("currentPlan"))


        def _parse_new_plan(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_plan = _parse_new_plan(d.pop("newPlan"))


        features = cast(list[str], d.pop("features"))


        spend_tools = cast(list[str], d.pop("spendTools"))


        provider_lines = cast(list[str], d.pop("providerLines"))


        end_user_agreement_comparison_type_0 = cls(
            current_plan=current_plan,
            new_plan=new_plan,
            features=features,
            spend_tools=spend_tools,
            provider_lines=provider_lines,
        )


        end_user_agreement_comparison_type_0.additional_properties = d
        return end_user_agreement_comparison_type_0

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
