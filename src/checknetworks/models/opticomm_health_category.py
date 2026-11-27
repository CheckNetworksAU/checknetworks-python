from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.opticomm_health_category_health_category_item_item import OpticommHealthCategoryHealthCategoryItemItem





T = TypeVar("T", bound="OpticommHealthCategory")



@_attrs_define
class OpticommHealthCategory:
    """ One health category from the carrier's report, verbatim.

        Attributes:
            type_ (str | Unset):  Example: Connectivity.
            version (str | Unset):
            health_category_item (list[OpticommHealthCategoryHealthCategoryItemItem] | Unset):
     """

    type_: str | Unset = UNSET
    version: str | Unset = UNSET
    health_category_item: list[OpticommHealthCategoryHealthCategoryItemItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_health_category_health_category_item_item import OpticommHealthCategoryHealthCategoryItemItem # noqa: PLC0415
        type_ = self.type_

        version = self.version

        health_category_item: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.health_category_item, Unset):
            health_category_item = []
            for health_category_item_item_data in self.health_category_item:
                health_category_item_item = health_category_item_item_data.to_dict()
                health_category_item.append(health_category_item_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if version is not UNSET:
            field_dict["version"] = version
        if health_category_item is not UNSET:
            field_dict["healthCategoryItem"] = health_category_item

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_health_category_health_category_item_item import OpticommHealthCategoryHealthCategoryItemItem # noqa: PLC0415
        d = dict(src_dict)
        type_ = d.pop("type", UNSET)

        version = d.pop("version", UNSET)

        _health_category_item = d.pop("healthCategoryItem", UNSET)
        health_category_item: list[OpticommHealthCategoryHealthCategoryItemItem] | Unset = UNSET
        if _health_category_item is not UNSET:
            health_category_item = []
            for health_category_item_item_data in _health_category_item:
                health_category_item_item = OpticommHealthCategoryHealthCategoryItemItem.from_dict(health_category_item_item_data)



                health_category_item.append(health_category_item_item)


        opticomm_health_category = cls(
            type_=type_,
            version=version,
            health_category_item=health_category_item,
        )


        opticomm_health_category.additional_properties = d
        return opticomm_health_category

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
