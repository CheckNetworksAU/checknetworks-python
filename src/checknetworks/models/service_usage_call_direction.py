from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ServiceUsageCallDirection")



@_attrs_define
class ServiceUsageCallDirection:
    """ The calls in one direction. Each direction bills on its own invoice lines.

        Attributes:
            count (int):
            seconds (int):
            charge_ex_gst (str):  Example: 12.10.
     """

    count: int
    seconds: int
    charge_ex_gst: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        count = self.count

        seconds = self.seconds

        charge_ex_gst = self.charge_ex_gst


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "count": count,
            "seconds": seconds,
            "chargeExGst": charge_ex_gst,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        count = d.pop("count")

        seconds = d.pop("seconds")

        charge_ex_gst = d.pop("chargeExGst")

        service_usage_call_direction = cls(
            count=count,
            seconds=seconds,
            charge_ex_gst=charge_ex_gst,
        )


        service_usage_call_direction.additional_properties = d
        return service_usage_call_direction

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
