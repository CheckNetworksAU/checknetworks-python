from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="DataServiceSpeed")



@_attrs_define
class DataServiceSpeed:
    """ The speed of the service's plan, in Mbps.

        Attributes:
            down_mbps (int | None):  Example: 100.
            up_mbps (int | None):  Example: 20.
     """

    down_mbps: int | None
    up_mbps: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        down_mbps: int | None
        down_mbps = self.down_mbps

        up_mbps: int | None
        up_mbps = self.up_mbps


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "downMbps": down_mbps,
            "upMbps": up_mbps,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_down_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        down_mbps = _parse_down_mbps(d.pop("downMbps"))


        def _parse_up_mbps(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        up_mbps = _parse_up_mbps(d.pop("upMbps"))


        data_service_speed = cls(
            down_mbps=down_mbps,
            up_mbps=up_mbps,
        )


        data_service_speed.additional_properties = d
        return data_service_speed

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
