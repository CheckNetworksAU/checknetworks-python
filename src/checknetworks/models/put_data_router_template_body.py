from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.put_data_router_template_body_wifi_security import check_put_data_router_template_body_wifi_security
from ..models.put_data_router_template_body_wifi_security import PutDataRouterTemplateBodyWifiSecurity
from typing import cast






T = TypeVar("T", bound="PutDataRouterTemplateBody")



@_attrs_define
class PutDataRouterTemplateBody:
    """ 
        Attributes:
            wifi_name_prefix (str): Letters, digits, spaces and common symbols, not starting with a space. Example: Acme-.
            wifi_security (PutDataRouterTemplateBodyWifiSecurity): One of the model's `wifiSecuritiesOffered`. Example:
                wpa2_wpa3.
            lan_address (str): A private IPv4 address, not ending in 0 or 255. The network is its `/24`. Example:
                192.168.1.1.
            dhcp_from (str): On the router's own network. The range cannot hold `lanAddress`. Example: 192.168.1.100.
            dhcp_to (str):  Example: 192.168.1.200.
     """

    wifi_name_prefix: str
    wifi_security: PutDataRouterTemplateBodyWifiSecurity
    lan_address: str
    dhcp_from: str
    dhcp_to: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        wifi_name_prefix = self.wifi_name_prefix

        wifi_security: str = self.wifi_security

        lan_address = self.lan_address

        dhcp_from = self.dhcp_from

        dhcp_to = self.dhcp_to


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "wifiNamePrefix": wifi_name_prefix,
            "wifiSecurity": wifi_security,
            "lanAddress": lan_address,
            "dhcpFrom": dhcp_from,
            "dhcpTo": dhcp_to,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        wifi_name_prefix = d.pop("wifiNamePrefix")

        wifi_security = check_put_data_router_template_body_wifi_security(d.pop("wifiSecurity"))




        lan_address = d.pop("lanAddress")

        dhcp_from = d.pop("dhcpFrom")

        dhcp_to = d.pop("dhcpTo")

        put_data_router_template_body = cls(
            wifi_name_prefix=wifi_name_prefix,
            wifi_security=wifi_security,
            lan_address=lan_address,
            dhcp_from=dhcp_from,
            dhcp_to=dhcp_to,
        )


        put_data_router_template_body.additional_properties = d
        return put_data_router_template_body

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
