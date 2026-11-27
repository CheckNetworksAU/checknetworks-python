from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="OpticommHealthCategoryHealthCategoryItemItem")



@_attrs_define
class OpticommHealthCategoryHealthCategoryItemItem:
    """ 
        Attributes:
            type_ (str | Unset):
            id (str | Unset):  Example: Session Status.
            status (str | Unset): RAG. Example: Green.
            value (str | Unset):
            unit (str | Unset):
            time_stamp (str | Unset):
     """

    type_: str | Unset = UNSET
    id: str | Unset = UNSET
    status: str | Unset = UNSET
    value: str | Unset = UNSET
    unit: str | Unset = UNSET
    time_stamp: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        id = self.id

        status = self.status

        value = self.value

        unit = self.unit

        time_stamp = self.time_stamp


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status
        if value is not UNSET:
            field_dict["value"] = value
        if unit is not UNSET:
            field_dict["unit"] = unit
        if time_stamp is not UNSET:
            field_dict["timeStamp"] = time_stamp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("@type", UNSET)

        id = d.pop("id", UNSET)

        status = d.pop("status", UNSET)

        value = d.pop("value", UNSET)

        unit = d.pop("unit", UNSET)

        time_stamp = d.pop("timeStamp", UNSET)

        opticomm_health_category_health_category_item_item = cls(
            type_=type_,
            id=id,
            status=status,
            value=value,
            unit=unit,
            time_stamp=time_stamp,
        )


        opticomm_health_category_health_category_item_item.additional_properties = d
        return opticomm_health_category_health_category_item_item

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
