from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PatchDataServiceRouterBody")



@_attrs_define
class PatchDataServiceRouterBody:
    """ 
        Attributes:
            wifi_name (str | Unset): Letters, digits, spaces and common symbols, not starting or ending with a space.
                Example: WiFi-Smith.
            wifi_password (str | Unset): Letters, digits and common symbols, with no spaces.
     """

    wifi_name: str | Unset = UNSET
    wifi_password: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        wifi_name = self.wifi_name

        wifi_password = self.wifi_password


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if wifi_name is not UNSET:
            field_dict["wifiName"] = wifi_name
        if wifi_password is not UNSET:
            field_dict["wifiPassword"] = wifi_password

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        wifi_name = d.pop("wifiName", UNSET)

        wifi_password = d.pop("wifiPassword", UNSET)

        patch_data_service_router_body = cls(
            wifi_name=wifi_name,
            wifi_password=wifi_password,
        )


        patch_data_service_router_body.additional_properties = d
        return patch_data_service_router_body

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
