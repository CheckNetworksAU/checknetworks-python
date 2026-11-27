from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_account_usage_response_200_result_groups_item_group import check_get_account_usage_response_200_result_groups_item_group
from ..models.get_account_usage_response_200_result_groups_item_group import GetAccountUsageResponse200ResultGroupsItemGroup
from typing import cast

if TYPE_CHECKING:
  from ..models.get_account_usage_response_200_result_groups_item_items_item import GetAccountUsageResponse200ResultGroupsItemItemsItem





T = TypeVar("T", bound="GetAccountUsageResponse200ResultGroupsItem")



@_attrs_define
class GetAccountUsageResponse200ResultGroupsItem:
    """ 
        Attributes:
            group (GetAccountUsageResponse200ResultGroupsItemGroup):
            label (str):  Example: Voice.
            subtotal_ex_gst (str):  Example: 120.50.
            subtotal_gst (str):  Example: 12.05.
            subtotal_inc_gst (str):  Example: 132.55.
            items (list[GetAccountUsageResponse200ResultGroupsItemItemsItem]):
     """

    group: GetAccountUsageResponse200ResultGroupsItemGroup
    label: str
    subtotal_ex_gst: str
    subtotal_gst: str
    subtotal_inc_gst: str
    items: list[GetAccountUsageResponse200ResultGroupsItemItemsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_account_usage_response_200_result_groups_item_items_item import GetAccountUsageResponse200ResultGroupsItemItemsItem # noqa: PLC0415
        group: str = self.group

        label = self.label

        subtotal_ex_gst = self.subtotal_ex_gst

        subtotal_gst = self.subtotal_gst

        subtotal_inc_gst = self.subtotal_inc_gst

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "group": group,
            "label": label,
            "subtotalExGst": subtotal_ex_gst,
            "subtotalGst": subtotal_gst,
            "subtotalIncGst": subtotal_inc_gst,
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_usage_response_200_result_groups_item_items_item import GetAccountUsageResponse200ResultGroupsItemItemsItem # noqa: PLC0415
        d = dict(src_dict)
        group = check_get_account_usage_response_200_result_groups_item_group(d.pop("group"))




        label = d.pop("label")

        subtotal_ex_gst = d.pop("subtotalExGst")

        subtotal_gst = d.pop("subtotalGst")

        subtotal_inc_gst = d.pop("subtotalIncGst")

        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = GetAccountUsageResponse200ResultGroupsItemItemsItem.from_dict(items_item_data)



            items.append(items_item)


        get_account_usage_response_200_result_groups_item = cls(
            group=group,
            label=label,
            subtotal_ex_gst=subtotal_ex_gst,
            subtotal_gst=subtotal_gst,
            subtotal_inc_gst=subtotal_inc_gst,
            items=items,
        )


        get_account_usage_response_200_result_groups_item.additional_properties = d
        return get_account_usage_response_200_result_groups_item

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
