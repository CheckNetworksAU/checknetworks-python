from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.scam_block_report_item_category import check_scam_block_report_item_category
from ..models.scam_block_report_item_category import ScamBlockReportItemCategory
from typing import cast






T = TypeVar("T", bound="ScamBlockReportItem")



@_attrs_define
class ScamBlockReportItem:
    """ One row of the return.

        Attributes:
            item (str): The row's item number in its appendix. Example: 1.1.
            category (ScamBlockReportItemCategory): Our name for the row.
            label (str):  Example: Invalid or unallocated Australian numbers.
            count (int):  Example: 12.
     """

    item: str
    category: ScamBlockReportItemCategory
    label: str
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        item = self.item

        category: str = self.category

        label = self.label

        count = self.count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "item": item,
            "category": category,
            "label": label,
            "count": count,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        item = d.pop("item")

        category = check_scam_block_report_item_category(d.pop("category"))




        label = d.pop("label")

        count = d.pop("count")

        scam_block_report_item = cls(
            item=item,
            category=category,
            label=label,
            count=count,
        )


        scam_block_report_item.additional_properties = d
        return scam_block_report_item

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
