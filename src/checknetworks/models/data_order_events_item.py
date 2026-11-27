from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_order_events_item_kind import check_data_order_events_item_kind
from ..models.data_order_events_item_kind import DataOrderEventsItemKind
from typing import cast
import datetime






T = TypeVar("T", bound="DataOrderEventsItem")



@_attrs_define
class DataOrderEventsItem:
    """ 
        Attributes:
            at (datetime.datetime | None):
            kind (DataOrderEventsItemKind):
            description (str):  Example: Order Submitted.
     """

    at: datetime.datetime | None
    kind: DataOrderEventsItemKind
    description: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        at: None | str
        if isinstance(self.at, datetime.datetime):
            at = self.at.isoformat()
        else:
            at = self.at

        kind: str = self.kind

        description = self.description


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "at": at,
            "kind": kind,
            "description": description,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                at_type_0 = datetime.datetime.fromisoformat(data)



                return at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        at = _parse_at(d.pop("at"))


        kind = check_data_order_events_item_kind(d.pop("kind"))




        description = d.pop("description")

        data_order_events_item = cls(
            at=at,
            kind=kind,
            description=description,
        )


        data_order_events_item.additional_properties = d
        return data_order_events_item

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
