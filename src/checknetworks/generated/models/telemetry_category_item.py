from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.telemetry_measurement import TelemetryMeasurement
  from ..models.telemetry_measurement_period import TelemetryMeasurementPeriod





T = TypeVar("T", bound="TelemetryCategoryItem")



@_attrs_define
class TelemetryCategoryItem:
    """ 
        Attributes:
            type_ (str | Unset):
            id (str | Unset):
            measurement_period (TelemetryMeasurementPeriod | Unset):
            measurement (list[TelemetryMeasurement] | Unset):
     """

    type_: str | Unset = UNSET
    id: str | Unset = UNSET
    measurement_period: TelemetryMeasurementPeriod | Unset = UNSET
    measurement: list[TelemetryMeasurement] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.telemetry_measurement import TelemetryMeasurement # noqa: PLC0415
        from ..models.telemetry_measurement_period import TelemetryMeasurementPeriod # noqa: PLC0415
        type_ = self.type_

        id = self.id

        measurement_period: dict[str, Any] | Unset = UNSET
        if not isinstance(self.measurement_period, Unset):
            measurement_period = self.measurement_period.to_dict()

        measurement: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.measurement, Unset):
            measurement = []
            for measurement_item_data in self.measurement:
                measurement_item = measurement_item_data.to_dict()
                measurement.append(measurement_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["@type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if measurement_period is not UNSET:
            field_dict["measurementPeriod"] = measurement_period
        if measurement is not UNSET:
            field_dict["measurement"] = measurement

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.telemetry_measurement import TelemetryMeasurement # noqa: PLC0415
        from ..models.telemetry_measurement_period import TelemetryMeasurementPeriod # noqa: PLC0415
        d = dict(src_dict)
        type_ = d.pop("@type", UNSET)

        id = d.pop("id", UNSET)

        _measurement_period = d.pop("measurementPeriod", UNSET)
        measurement_period: TelemetryMeasurementPeriod | Unset
        if isinstance(_measurement_period,  Unset):
            measurement_period = UNSET
        else:
            measurement_period = TelemetryMeasurementPeriod.from_dict(_measurement_period)




        _measurement = d.pop("measurement", UNSET)
        measurement: list[TelemetryMeasurement] | Unset = UNSET
        if _measurement is not UNSET:
            measurement = []
            for measurement_item_data in _measurement:
                measurement_item = TelemetryMeasurement.from_dict(measurement_item_data)



                measurement.append(measurement_item)


        telemetry_category_item = cls(
            type_=type_,
            id=id,
            measurement_period=measurement_period,
            measurement=measurement,
        )


        telemetry_category_item.additional_properties = d
        return telemetry_category_item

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
