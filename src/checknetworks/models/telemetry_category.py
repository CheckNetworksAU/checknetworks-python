from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.telemetry_category_item import TelemetryCategoryItem





T = TypeVar("T", bound="TelemetryCategory")



@_attrs_define
class TelemetryCategory:
    """ 
        Attributes:
            type_ (str | Unset):
            version (str | Unset):
            telemetry_category_item (list[TelemetryCategoryItem] | Unset):
     """

    type_: str | Unset = UNSET
    version: str | Unset = UNSET
    telemetry_category_item: list[TelemetryCategoryItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.telemetry_category_item import TelemetryCategoryItem # noqa: PLC0415
        type_ = self.type_

        version = self.version

        telemetry_category_item: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.telemetry_category_item, Unset):
            telemetry_category_item = []
            for telemetry_category_item_item_data in self.telemetry_category_item:
                telemetry_category_item_item = telemetry_category_item_item_data.to_dict()
                telemetry_category_item.append(telemetry_category_item_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if version is not UNSET:
            field_dict["version"] = version
        if telemetry_category_item is not UNSET:
            field_dict["telemetryCategoryItem"] = telemetry_category_item

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.telemetry_category_item import TelemetryCategoryItem # noqa: PLC0415
        d = dict(src_dict)
        type_ = d.pop("type", UNSET)

        version = d.pop("version", UNSET)

        _telemetry_category_item = d.pop("telemetryCategoryItem", UNSET)
        telemetry_category_item: list[TelemetryCategoryItem] | Unset = UNSET
        if _telemetry_category_item is not UNSET:
            telemetry_category_item = []
            for telemetry_category_item_item_data in _telemetry_category_item:
                telemetry_category_item_item = TelemetryCategoryItem.from_dict(telemetry_category_item_item_data)



                telemetry_category_item.append(telemetry_category_item_item)


        telemetry_category = cls(
            type_=type_,
            version=version,
            telemetry_category_item=telemetry_category_item,
        )


        telemetry_category.additional_properties = d
        return telemetry_category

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
