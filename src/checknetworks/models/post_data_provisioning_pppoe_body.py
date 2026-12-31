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
from ..models.post_data_provisioning_pppoe_body_routed_prefixes_item import check_post_data_provisioning_pppoe_body_routed_prefixes_item
from ..models.post_data_provisioning_pppoe_body_routed_prefixes_item import PostDataProvisioningPppoeBodyRoutedPrefixesItem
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
            routed_prefixes (list[PostDataProvisioningPppoeBodyRoutedPrefixesItem] | Unset): Routed IPv4 blocks by prefix
                length (`32`, `30`, `29`, `28` or `27`), routed to the static address, so send `staticIp: true` with them. They
                are added once the service is live, and a monthly charge applies to each from then. Up to 64 addresses in all;
                16 or more need `routedPrefixJustification` and wait for our approval once the service is live. Refused with
                `422` `routed_prefix_not_offered` without a static address, or where the carrier holds the address.
            routed_prefix_justification (None | str | Unset): What the routed IPv4 is for. Needed for 16 or more addresses.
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
    routed_prefixes: list[PostDataProvisioningPppoeBodyRoutedPrefixesItem] | Unset = UNSET
    routed_prefix_justification: None | str | Unset = UNSET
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

        routed_prefixes: list[int] | Unset = UNSET
        if not isinstance(self.routed_prefixes, Unset):
            routed_prefixes = []
            for routed_prefixes_item_data in self.routed_prefixes:
                routed_prefixes_item: int = routed_prefixes_item_data
                routed_prefixes.append(routed_prefixes_item)



        routed_prefix_justification: None | str | Unset
        if isinstance(self.routed_prefix_justification, Unset):
            routed_prefix_justification = UNSET
        else:
            routed_prefix_justification = self.routed_prefix_justification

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
        if routed_prefixes is not UNSET:
            field_dict["routedPrefixes"] = routed_prefixes
        if routed_prefix_justification is not UNSET:
            field_dict["routedPrefixJustification"] = routed_prefix_justification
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


        _routed_prefixes = d.pop("routedPrefixes", UNSET)
        routed_prefixes: list[PostDataProvisioningPppoeBodyRoutedPrefixesItem] | Unset = UNSET
        if _routed_prefixes is not UNSET:
            routed_prefixes = []
            for routed_prefixes_item_data in _routed_prefixes:
                routed_prefixes_item = check_post_data_provisioning_pppoe_body_routed_prefixes_item(routed_prefixes_item_data)



                routed_prefixes.append(routed_prefixes_item)


        def _parse_routed_prefix_justification(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        routed_prefix_justification = _parse_routed_prefix_justification(d.pop("routedPrefixJustification", UNSET))


        ipv6 = d.pop("ipv6", UNSET)

        username = d.pop("username", UNSET)

        password = d.pop("password", UNSET)

        post_data_provisioning_pppoe_body = cls(
            order_number=order_number,
            static_ip=static_ip,
            ipv_4_type=ipv_4_type,
            routed_prefixes=routed_prefixes,
            routed_prefix_justification=routed_prefix_justification,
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
