from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.telemetry_measurement_period_unit import check_telemetry_measurement_period_unit
from ..models.telemetry_measurement_period_unit import TelemetryMeasurementPeriodUnit
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TelemetryMeasurementPeriod")



@_attrs_define
class TelemetryMeasurementPeriod:
    """ 
        Attributes:
            unit (TelemetryMeasurementPeriodUnit | Unset):  Example: Hours.
            value (str | Unset):
     """

    unit: TelemetryMeasurementPeriodUnit | Unset = UNSET
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit


        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if unit is not UNSET:
            field_dict["unit"] = unit
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _unit = d.pop("unit", UNSET)
        unit: TelemetryMeasurementPeriodUnit | Unset
        if isinstance(_unit,  Unset):
            unit = UNSET
        else:
            unit = check_telemetry_measurement_period_unit(_unit)




        value = d.pop("value", UNSET)

        telemetry_measurement_period = cls(
            unit=unit,
            value=value,
        )


        telemetry_measurement_period.additional_properties = d
        return telemetry_measurement_period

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
