from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetDataServiceRouterPasswordsResponse200Result")



@_attrs_define
class GetDataServiceRouterPasswordsResponse200Result:
    """ 
        Attributes:
            service_id (str):  Example: PRI000123456789.
            wifi_name (str):  Example: WiFi-k7mq.
            wifi_password (str):
            management_username (str):  Example: cn-4f9k2m7qx1zc8bvd.
            management_password (str):
     """

    service_id: str
    wifi_name: str
    wifi_password: str
    management_username: str
    management_password: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        service_id = self.service_id

        wifi_name = self.wifi_name

        wifi_password = self.wifi_password

        management_username = self.management_username

        management_password = self.management_password


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceId": service_id,
            "wifiName": wifi_name,
            "wifiPassword": wifi_password,
            "managementUsername": management_username,
            "managementPassword": management_password,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_id = d.pop("serviceId")

        wifi_name = d.pop("wifiName")

        wifi_password = d.pop("wifiPassword")

        management_username = d.pop("managementUsername")

        management_password = d.pop("managementPassword")

        get_data_service_router_passwords_response_200_result = cls(
            service_id=service_id,
            wifi_name=wifi_name,
            wifi_password=wifi_password,
            management_username=management_username,
            management_password=management_password,
        )


        get_data_service_router_passwords_response_200_result.additional_properties = d
        return get_data_service_router_passwords_response_200_result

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
