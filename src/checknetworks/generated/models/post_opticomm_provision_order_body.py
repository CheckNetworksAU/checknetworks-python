from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_opticomm_provision_order_body_ipv_6_method import check_post_opticomm_provision_order_body_ipv_6_method
from ..models.post_opticomm_provision_order_body_ipv_6_method import PostOpticommProvisionOrderBodyIpv6Method
from ..models.post_opticomm_provision_order_body_protocol import check_post_opticomm_provision_order_body_protocol
from ..models.post_opticomm_provision_order_body_protocol import PostOpticommProvisionOrderBodyProtocol
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PostOpticommProvisionOrderBody")



@_attrs_define
class PostOpticommProvisionOrderBody:
    """ 
        Attributes:
            order_ref (str): The Check Networks Reference ID of the Opticomm Connect Order to be provisioned.
                Orders that are marked "Rejected" will have any provisioning requests rejected too.
            fixed_ip (bool | Unset): (Optional) Assign a Fixed IPv4 address to a Layer 3 Service.
                NOTE: Fees and charges may apply - refer to your Agreement for details.
                Leave empty to have Check Networks assign a Dynamic address instead.
                Do not specify this field for a Layer 2 Order.
                 Default: False.
            ipv_6_method (PostOpticommProvisionOrderBodyIpv6Method | Unset): (Optional) Enable IPv6 for a Layer 3 service.
                Left unspecified, IPv6 is enabled.
                NOTES:
                 - There is no charge for enabling IPv6 for a service.
                 - Can be applied whether `fixedIp` is specified or not.
                 - The End User's CPE may need configuring to enable IPv6.
                 - You can safely assign IPv6 to services without IPv6 support.
                 - IPv6 Addresses and Prefixes will be assigned at processing.
                 - Do not specify this field for a Layer 2 Order.

                OPTIONS:
                 - 'Disabled' - Do not enable IPv6 for this service.
                 - 'DHCPv6' - Enable IPv6 via DHCPv6 with Prefix Delegation.
            protocol (PostOpticommProvisionOrderBodyProtocol | Unset): (Optional) The protocol used to connect and
                authenticate the Layer 3 service within RADIUS.
                The default "IPoE" is preferred.  If using "PPPoE" you must provide the EXACT username and password configured
                on the end-user's device.
                PPPoE requires a realm on your account. Contact support if you do not have one.
                Do not specify this field for a Layer 2 Order.
            username (str | Unset): (Optional) - For `protocol` = "PPPoE" only.
                The PPPoE Username the user will authenticate with, without a realm —
                your realm is appended for you.
                Leave it out and a username is generated with the service.
                Do not specify this field for a Layer 2 Order.
            password (str | Unset): (Optional) - For `protocol` = "PPPoE" only.
                The PPPoE Password the user will authenticate with.
                Leave it out and a password is generated with the service.
                Do not specify this field for a Layer 2 Order.
            destination (UUID | Unset): (Conditional) - Required for Layer 2 Orders. Layer 2 is not offered at the moment: a
                request with a destination answers 422.
                The Peer NNI to use as the "Destination" of the Layer 2 link for this Service, where its traffic will be handed
                over to you.
                Use the Layer 2 Destinations API (`GET /opticomm/provisioning/layer2/destinations`) for allowed values.
                Do not specify this field for a Layer 3 Order.
     """

    order_ref: str
    fixed_ip: bool | Unset = False
    ipv_6_method: PostOpticommProvisionOrderBodyIpv6Method | Unset = UNSET
    protocol: PostOpticommProvisionOrderBodyProtocol | Unset = UNSET
    username: str | Unset = UNSET
    password: str | Unset = UNSET
    destination: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order_ref = self.order_ref

        fixed_ip = self.fixed_ip

        ipv_6_method: str | Unset = UNSET
        if not isinstance(self.ipv_6_method, Unset):
            ipv_6_method = self.ipv_6_method


        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol


        username = self.username

        password = self.password

        destination: str | Unset = UNSET
        if not isinstance(self.destination, Unset):
            destination = str(self.destination)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "orderRef": order_ref,
        })
        if fixed_ip is not UNSET:
            field_dict["fixedIp"] = fixed_ip
        if ipv_6_method is not UNSET:
            field_dict["ipv6Method"] = ipv_6_method
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if username is not UNSET:
            field_dict["username"] = username
        if password is not UNSET:
            field_dict["password"] = password
        if destination is not UNSET:
            field_dict["destination"] = destination

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order_ref = d.pop("orderRef")

        fixed_ip = d.pop("fixedIp", UNSET)

        _ipv_6_method = d.pop("ipv6Method", UNSET)
        ipv_6_method: PostOpticommProvisionOrderBodyIpv6Method | Unset
        if isinstance(_ipv_6_method,  Unset):
            ipv_6_method = UNSET
        else:
            ipv_6_method = check_post_opticomm_provision_order_body_ipv_6_method(_ipv_6_method)




        _protocol = d.pop("protocol", UNSET)
        protocol: PostOpticommProvisionOrderBodyProtocol | Unset
        if isinstance(_protocol,  Unset):
            protocol = UNSET
        else:
            protocol = check_post_opticomm_provision_order_body_protocol(_protocol)




        username = d.pop("username", UNSET)

        password = d.pop("password", UNSET)

        _destination = d.pop("destination", UNSET)
        destination: UUID | Unset
        if isinstance(_destination,  Unset):
            destination = UNSET
        else:
            destination = UUID(_destination)




        post_opticomm_provision_order_body = cls(
            order_ref=order_ref,
            fixed_ip=fixed_ip,
            ipv_6_method=ipv_6_method,
            protocol=protocol,
            username=username,
            password=password,
            destination=destination,
        )


        post_opticomm_provision_order_body.additional_properties = d
        return post_opticomm_provision_order_body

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
