from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.scam_block_report_item import ScamBlockReportItem





T = TypeVar("T", bound="ScamBlockReportMessages")



@_attrs_define
class ScamBlockReportMessages:
    """ Appendix E, scam messages blocked.

        Attributes:
            total (int): Item 1, the sum of the rows.
            items (list[ScamBlockReportItem]): Every row, zeros included.
     """

    total: int
    items: list[ScamBlockReportItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.scam_block_report_item import ScamBlockReportItem # noqa: PLC0415
        total = self.total

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "total": total,
            "items": items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scam_block_report_item import ScamBlockReportItem # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total")

        items = []
        _items = d.pop("items")
        for items_item_data in (_items):
            items_item = ScamBlockReportItem.from_dict(items_item_data)



            items.append(items_item)


        scam_block_report_messages = cls(
            total=total,
            items=items,
        )


        scam_block_report_messages.additional_properties = d
        return scam_block_report_messages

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
