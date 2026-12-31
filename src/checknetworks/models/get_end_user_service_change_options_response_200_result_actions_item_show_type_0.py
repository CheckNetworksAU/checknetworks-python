from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0")



@_attrs_define
class GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0:
    """ 
        Attributes:
            spend_tools (list[str]): How they can watch their spend.
            provider_lines (list[str]): Your own lines, from End-User Changes in your Retail Settings.
            supplier (str): Who supplies the service.
     """

    spend_tools: list[str]
    provider_lines: list[str]
    supplier: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        spend_tools = self.spend_tools



        provider_lines = self.provider_lines



        supplier = self.supplier


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "spendTools": spend_tools,
            "providerLines": provider_lines,
            "supplier": supplier,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        spend_tools = cast(list[str], d.pop("spendTools"))


        provider_lines = cast(list[str], d.pop("providerLines"))


        supplier = d.pop("supplier")

        get_end_user_service_change_options_response_200_result_actions_item_show_type_0 = cls(
            spend_tools=spend_tools,
            provider_lines=provider_lines,
            supplier=supplier,
        )


        get_end_user_service_change_options_response_200_result_actions_item_show_type_0.additional_properties = d
        return get_end_user_service_change_options_response_200_result_actions_item_show_type_0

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
