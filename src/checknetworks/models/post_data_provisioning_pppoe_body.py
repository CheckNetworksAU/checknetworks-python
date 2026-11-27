from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="PostDataProvisioningPppoeBody")



@_attrs_define
class PostDataProvisioningPppoeBody:
    """ 
        Attributes:
            order_number (str): The Order to provision (your PND reference or the carrier order number).
            static_ip (bool | Unset): Hold the service's IPv4 address stable (and allow custom reverse DNS). Default: False.
            ipv6 (bool | Unset): Provision IPv6 (a /64 on-link prefix and a delegated prefix). The delegated prefix size is
                plan-dependent: /56 by default, or /48 where your plan or service is configured for it. Set false for an
                IPv4-only service. Default: True.
            username (str | Unset): (Optional) The name part of the PPPoE login — your realm is
                appended, so do not include "@".

                Letters, numbers, full stops, underscores and hyphens. Must
                not already be in use.
                 Example: smith-family.
            password (str | Unset): (Optional) The PPPoE password. Generated for you when not supplied. 8 to 64 printable
                ASCII characters, with no single quote (') or backslash (\\): the same rule as a later change with PATCH
                /data/radius/{ref}/password.
     """

    order_number: str
    static_ip: bool | Unset = False
    ipv6: bool | Unset = True
    username: str | Unset = UNSET
    password: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_number = self.order_number

        static_ip = self.static_ip

        ipv6 = self.ipv6

        username = self.username

        password = self.password


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderNumber": order_number,
        })
        if static_ip is not UNSET:
            field_dict["staticIp"] = static_ip
        if ipv6 is not UNSET:
            field_dict["ipv6"] = ipv6
        if username is not UNSET:
            field_dict["username"] = username
        if password is not UNSET:
            field_dict["password"] = password

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_number = d.pop("orderNumber")

        static_ip = d.pop("staticIp", UNSET)

        ipv6 = d.pop("ipv6", UNSET)

        username = d.pop("username", UNSET)

        password = d.pop("password", UNSET)

        post_data_provisioning_pppoe_body = cls(
            order_number=order_number,
            static_ip=static_ip,
            ipv6=ipv6,
            username=username,
            password=password,
        )


        post_data_provisioning_pppoe_body.additional_properties = d
        return post_data_provisioning_pppoe_body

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
