from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_data_provisioning_pppoe_body_ipv_4_type_type_1 import check_post_data_provisioning_pppoe_body_ipv_4_type_type_1
from ..models.post_data_provisioning_pppoe_body_ipv_4_type_type_1 import PostDataProvisioningPppoeBodyIpv4TypeType1
from ..models.post_data_provisioning_pppoe_body_ipv_4_type_type_2_type_1 import check_post_data_provisioning_pppoe_body_ipv_4_type_type_2_type_1
from ..models.post_data_provisioning_pppoe_body_ipv_4_type_type_2_type_1 import PostDataProvisioningPppoeBodyIpv4TypeType2Type1
from ..models.post_data_provisioning_pppoe_body_ipv_4_type_type_3_type_1 import check_post_data_provisioning_pppoe_body_ipv_4_type_type_3_type_1
from ..models.post_data_provisioning_pppoe_body_ipv_4_type_type_3_type_1 import PostDataProvisioningPppoeBodyIpv4TypeType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PostDataProvisioningPppoeBody")



@_attrs_define
class PostDataProvisioningPppoeBody:
    """ 
        Attributes:
            order_number (str): The Order to provision (your PND reference or the carrier order number).
            static_ip (bool | Unset): Give the service a static public IPv4 address of its own. This also allows custom
                reverse DNS. The same as `ipv4Type: static`. Default: False.
            ipv_4_type (None | PostDataProvisioningPppoeBodyIpv4TypeType1 | PostDataProvisioningPppoeBodyIpv4TypeType2Type1
                | PostDataProvisioningPppoeBodyIpv4TypeType3Type1 | Unset): The IPv4 address type. `cgnat` is a shared address
                behind carrier-grade NAT, free, and what a service gets when you send neither this nor `staticIp`. `dynamic` is
                a free public address of its own that can change on reconnect; we approve it first, and the service is built on
                CGNAT until we do. `static` is a public address that stays, with a monthly charge. With `staticIp`, the two must
                agree.
            routed_subnet (bool | Unset): Add a routed IPv4 /29, routed to the static address, so send `staticIp: true` with
                it. It is added once the service is live, and a monthly charge applies from then. Refused with `422`
                `routed_subnet_not_offered` without a static address, or where the carrier holds the address. Default: False.
            ipv6 (bool | Unset): Provision IPv6, which is a /64 on-link prefix and a delegated prefix. The delegated prefix
                size depends on the plan. It is /56 by default, or /48 where your plan or service is configured for it. Send
                false for an IPv4-only service. Default: True.
            username (str | Unset): The name part of the PPPoE login. We append your realm, so
                don't include "@".

                Use letters, numbers, full stops, underscores and hyphens. It
                must not already be in use.
                 Example: smith-family.
            password (str | Unset): The PPPoE password. We generate one if you don't send it. Use 8 to 64 printable ASCII
                characters, with no single quote (') or backslash (\\). The same rule applies to a later change with PATCH
                /data/radius/{ref}/password.
     """

    order_number: str
    static_ip: bool | Unset = False
    ipv_4_type: None | PostDataProvisioningPppoeBodyIpv4TypeType1 | PostDataProvisioningPppoeBodyIpv4TypeType2Type1 | PostDataProvisioningPppoeBodyIpv4TypeType3Type1 | Unset = UNSET
    routed_subnet: bool | Unset = False
    ipv6: bool | Unset = True
    username: str | Unset = UNSET
    password: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_number = self.order_number

        static_ip = self.static_ip

        ipv_4_type: None | str | Unset
        if isinstance(self.ipv_4_type, Unset):
            ipv_4_type = UNSET
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        elif isinstance(self.ipv_4_type, str):
            ipv_4_type = self.ipv_4_type
        else:
            ipv_4_type = self.ipv_4_type

        routed_subnet = self.routed_subnet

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
        if ipv_4_type is not UNSET:
            field_dict["ipv4Type"] = ipv_4_type
        if routed_subnet is not UNSET:
            field_dict["routedSubnet"] = routed_subnet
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

        def _parse_ipv_4_type(data: object) -> None | PostDataProvisioningPppoeBodyIpv4TypeType1 | PostDataProvisioningPppoeBodyIpv4TypeType2Type1 | PostDataProvisioningPppoeBodyIpv4TypeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_1 = check_post_data_provisioning_pppoe_body_ipv_4_type_type_1(data)



                return ipv_4_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_2_type_1 = check_post_data_provisioning_pppoe_body_ipv_4_type_type_2_type_1(data)



                return ipv_4_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_3_type_1 = check_post_data_provisioning_pppoe_body_ipv_4_type_type_3_type_1(data)



                return ipv_4_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PostDataProvisioningPppoeBodyIpv4TypeType1 | PostDataProvisioningPppoeBodyIpv4TypeType2Type1 | PostDataProvisioningPppoeBodyIpv4TypeType3Type1 | Unset, data)

        ipv_4_type = _parse_ipv_4_type(d.pop("ipv4Type", UNSET))


        routed_subnet = d.pop("routedSubnet", UNSET)

        ipv6 = d.pop("ipv6", UNSET)

        username = d.pop("username", UNSET)

        password = d.pop("password", UNSET)

        post_data_provisioning_pppoe_body = cls(
            order_number=order_number,
            static_ip=static_ip,
            ipv_4_type=ipv_4_type,
            routed_subnet=routed_subnet,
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
