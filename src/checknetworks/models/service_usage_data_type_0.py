from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ServiceUsageDataType0")



@_attrs_define
class ServiceUsageDataType0:
    """ The data service's traffic, as `GET /data/services/{ref}/usage` adds it up. We report data usage and never charge
    for it, so its charge is always `0.00`. Null for a service that carries no data.

        Attributes:
            bytes_down (int): Bytes sent to the service.
            bytes_up (int): Bytes sent from the service.
            charge_ex_gst (str):  Example: 0.00.
     """

    bytes_down: int
    bytes_up: int
    charge_ex_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        bytes_down = self.bytes_down

        bytes_up = self.bytes_up

        charge_ex_gst = self.charge_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "bytesDown": bytes_down,
            "bytesUp": bytes_up,
            "chargeExGst": charge_ex_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_down = d.pop("bytesDown")

        bytes_up = d.pop("bytesUp")

        charge_ex_gst = d.pop("chargeExGst")

        service_usage_data_type_0 = cls(
            bytes_down=bytes_down,
            bytes_up=bytes_up,
            charge_ex_gst=charge_ex_gst,
        )


        service_usage_data_type_0.additional_properties = d
        return service_usage_data_type_0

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
