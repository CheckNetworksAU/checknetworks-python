from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetAccountUsageResponse200ResultGroupsItemItemsItem")



@_attrs_define
class GetAccountUsageResponse200ResultGroupsItemItemsItem:
    """ 
        Attributes:
            description (str):  Example: Calls to Australian mobiles.
            quantity (float):  Example: 1.
            amount_ex_gst (str):  Example: 40.20.
            amount_gst (str):  Example: 4.02.
            amount_inc_gst (str):  Example: 44.22.
     """

    description: str
    quantity: float
    amount_ex_gst: str
    amount_gst: str
    amount_inc_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        description = self.description

        quantity = self.quantity

        amount_ex_gst = self.amount_ex_gst

        amount_gst = self.amount_gst

        amount_inc_gst = self.amount_inc_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "description": description,
            "quantity": quantity,
            "amountExGst": amount_ex_gst,
            "amountGst": amount_gst,
            "amountIncGst": amount_inc_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description")

        quantity = d.pop("quantity")

        amount_ex_gst = d.pop("amountExGst")

        amount_gst = d.pop("amountGst")

        amount_inc_gst = d.pop("amountIncGst")

        get_account_usage_response_200_result_groups_item_items_item = cls(
            description=description,
            quantity=quantity,
            amount_ex_gst=amount_ex_gst,
            amount_gst=amount_gst,
            amount_inc_gst=amount_inc_gst,
        )


        get_account_usage_response_200_result_groups_item_items_item.additional_properties = d
        return get_account_usage_response_200_result_groups_item_items_item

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
