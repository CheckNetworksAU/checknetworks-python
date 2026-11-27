from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.health_category_item_status_type_1 import check_health_category_item_status_type_1
from ..models.health_category_item_status_type_1 import HealthCategoryItemStatusType1
from ..models.health_category_item_status_type_2_type_1 import check_health_category_item_status_type_2_type_1
from ..models.health_category_item_status_type_2_type_1 import HealthCategoryItemStatusType2Type1
from ..models.health_category_item_status_type_3_type_1 import check_health_category_item_status_type_3_type_1
from ..models.health_category_item_status_type_3_type_1 import HealthCategoryItemStatusType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="HealthCategoryItem")



@_attrs_define
class HealthCategoryItem:
    """ One measurement. Any of `value`, `unit`, `status` and `timeStamp` is null when nbn has no reading for it.

        Attributes:
            type_ (str | Unset): Which reading of `id` this is, such as `Downstream` or `DoToday`. Example: Downstream.
            id (str | Unset):  Example: ActualLineRate.
            status (HealthCategoryItemStatusType1 | HealthCategoryItemStatusType2Type1 | HealthCategoryItemStatusType3Type1
                | None | Unset):  Example: Green.
            time_stamp (None | str | Unset):  Example: 2026-10-29T01:15:00.000Z.
            unit (None | str | Unset):  Example: Mbps.
            value (None | str | Unset):  Example: 60.1.
     """

    type_: str | Unset = UNSET
    id: str | Unset = UNSET
    status: HealthCategoryItemStatusType1 | HealthCategoryItemStatusType2Type1 | HealthCategoryItemStatusType3Type1 | None | Unset = UNSET
    time_stamp: None | str | Unset = UNSET
    unit: None | str | Unset = UNSET
    value: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        id = self.id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        elif isinstance(self.status, str):
            status = self.status
        else:
            status = self.status

        time_stamp: None | str | Unset
        if isinstance(self.time_stamp, Unset):
            time_stamp = UNSET
        else:
            time_stamp = self.time_stamp

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value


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
        if time_stamp is not UNSET:
            field_dict["timeStamp"] = time_stamp
        if unit is not UNSET:
            field_dict["unit"] = unit
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("@type", UNSET)

        id = d.pop("id", UNSET)

        def _parse_status(data: object) -> HealthCategoryItemStatusType1 | HealthCategoryItemStatusType2Type1 | HealthCategoryItemStatusType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = check_health_category_item_status_type_1(data)



                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_2_type_1 = check_health_category_item_status_type_2_type_1(data)



                return status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_3_type_1 = check_health_category_item_status_type_3_type_1(data)



                return status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HealthCategoryItemStatusType1 | HealthCategoryItemStatusType2Type1 | HealthCategoryItemStatusType3Type1 | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_time_stamp(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_stamp = _parse_time_stamp(d.pop("timeStamp", UNSET))


        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))


        health_category_item = cls(
            type_=type_,
            id=id,
            status=status,
            time_stamp=time_stamp,
            unit=unit,
            value=value,
        )


        health_category_item.additional_properties = d
        return health_category_item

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
