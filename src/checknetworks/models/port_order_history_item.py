from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.port_order_history_item_step import check_port_order_history_item_step
from ..models.port_order_history_item_step import PortOrderHistoryItemStep
from typing import cast
import datetime






T = TypeVar("T", bound="PortOrderHistoryItem")



@_attrs_define
class PortOrderHistoryItem:
    """ 
        Attributes:
            step (PortOrderHistoryItemStep):
            label (str):  Example: Submitted to the losing carrier.
            at (datetime.datetime):
     """

    step: PortOrderHistoryItemStep
    label: str
    at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        step: str = self.step

        label = self.label

        at = self.at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "step": step,
            "label": label,
            "at": at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        step = check_port_order_history_item_step(d.pop("step"))




        label = d.pop("label")

        at = datetime.datetime.fromisoformat(d.pop("at"))




        port_order_history_item = cls(
            step=step,
            label=label,
            at=at,
        )


        port_order_history_item.additional_properties = d
        return port_order_history_item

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
