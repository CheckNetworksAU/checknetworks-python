from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_service_health_report_checks_item_result_type_1 import check_data_service_health_report_checks_item_result_type_1
from ..models.data_service_health_report_checks_item_result_type_1 import DataServiceHealthReportChecksItemResultType1
from ..models.data_service_health_report_checks_item_result_type_2_type_1 import check_data_service_health_report_checks_item_result_type_2_type_1
from ..models.data_service_health_report_checks_item_result_type_2_type_1 import DataServiceHealthReportChecksItemResultType2Type1
from ..models.data_service_health_report_checks_item_result_type_3_type_1 import check_data_service_health_report_checks_item_result_type_3_type_1
from ..models.data_service_health_report_checks_item_result_type_3_type_1 import DataServiceHealthReportChecksItemResultType3Type1
from typing import cast






T = TypeVar("T", bound="DataServiceHealthReportChecksItem")



@_attrs_define
class DataServiceHealthReportChecksItem:
    """ 
        Attributes:
            category (str): The group the measurement is in, as the carrier names it. Example: Connectivity.
            name (str): The measurement, as the carrier names it. Example: Session Status.
            result (DataServiceHealthReportChecksItemResultType1 | DataServiceHealthReportChecksItemResultType2Type1 |
                DataServiceHealthReportChecksItemResultType3Type1 | None): The measurement's result; null when the carrier gave
                none.
            value (None | str): The measured value, as text.
            unit (None | str): The value's unit, when it has one.
     """

    category: str
    name: str
    result: DataServiceHealthReportChecksItemResultType1 | DataServiceHealthReportChecksItemResultType2Type1 | DataServiceHealthReportChecksItemResultType3Type1 | None
    value: None | str
    unit: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        category = self.category

        name = self.name

        result: None | str
        if isinstance(self.result, str):
            result = self.result
        elif isinstance(self.result, str):
            result = self.result
        elif isinstance(self.result, str):
            result = self.result
        else:
            result = self.result

        value: None | str
        value = self.value

        unit: None | str
        unit = self.unit


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "category": category,
            "name": name,
            "result": result,
            "value": value,
            "unit": unit,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = d.pop("category")

        name = d.pop("name")

        def _parse_result(data: object) -> DataServiceHealthReportChecksItemResultType1 | DataServiceHealthReportChecksItemResultType2Type1 | DataServiceHealthReportChecksItemResultType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_type_1 = check_data_service_health_report_checks_item_result_type_1(data)



                return result_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_type_2_type_1 = check_data_service_health_report_checks_item_result_type_2_type_1(data)



                return result_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_type_3_type_1 = check_data_service_health_report_checks_item_result_type_3_type_1(data)



                return result_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataServiceHealthReportChecksItemResultType1 | DataServiceHealthReportChecksItemResultType2Type1 | DataServiceHealthReportChecksItemResultType3Type1 | None, data)

        result = _parse_result(d.pop("result"))


        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))


        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))


        data_service_health_report_checks_item = cls(
            category=category,
            name=name,
            result=result,
            value=value,
            unit=unit,
        )


        data_service_health_report_checks_item.additional_properties = d
        return data_service_health_report_checks_item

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
