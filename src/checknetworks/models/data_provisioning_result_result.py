from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_provisioning_result_result_delivery_mode import check_data_provisioning_result_result_delivery_mode
from ..models.data_provisioning_result_result_delivery_mode import DataProvisioningResultResultDeliveryMode
from ..models.data_provisioning_result_result_protocol import check_data_provisioning_result_result_protocol
from ..models.data_provisioning_result_result_protocol import DataProvisioningResultResultProtocol
from ..models.data_provisioning_result_result_status import check_data_provisioning_result_result_status
from ..models.data_provisioning_result_result_status import DataProvisioningResultResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="DataProvisioningResultResult")



@_attrs_define
class DataProvisioningResultResult:
    """ 
        Attributes:
            id (None | str | Unset): The provisioning request reference. Track it with `GET /data/provisioning/{ref}`.
            order_number (str | Unset): The order the configuration was applied to.
            delivery_mode (DataProvisioningResultResultDeliveryMode | Unset): How the service will be handed to you.
            protocol (DataProvisioningResultResultProtocol | Unset): The Layer 3 session protocol. Null for Layer 2.
            static_ip (bool | None | Unset): Whether the IPv4 address is held stable. Null for Layer 2.
            ipv6 (bool | None | Unset): Whether IPv6 will be provisioned. Null for Layer 2.
            pppoe_username (None | str | Unset): PPPoE only. The full login the CPE dials with, once it exists. Null until
                the carrier accepts the order and the service is built.
            pppoe_realm (None | str | Unset): PPPoE only. Your account's realm.
            s_tag (int | None | Unset): Layer 2 only. The outer VLAN (S-Tag) your service is handed off on.
            c_tag (int | None | Unset): Layer 2 only. The inner VLAN (C-Tag) for this service. Null until we allocate it,
                unless you chose one.
            status (DataProvisioningResultResultStatus | Unset): Whether the service is built. Pending while the carrier is
                still working the order. Complete once it is done and the tags are final.
            handoff (None | str | Unset): Layer 2 only. The interconnect in use, or the string `accountDefault` when we used
                your default destination for the POI.
            warnings (list[str] | Unset): Layer 2 only. One sentence for each of your other pending orders that has chosen
                the same `cTag` on this interconnect, naming the order. The tag is still accepted: the service built first keeps
                it, and the other is refused when it is built. Empty otherwise. The same warning comes from `GET
                /data/interconnects/{interconnectId}/tags/{tag}` before you provision.
     """

    id: None | str | Unset = UNSET
    order_number: str | Unset = UNSET
    delivery_mode: DataProvisioningResultResultDeliveryMode | Unset = UNSET
    protocol: DataProvisioningResultResultProtocol | Unset = UNSET
    static_ip: bool | None | Unset = UNSET
    ipv6: bool | None | Unset = UNSET
    pppoe_username: None | str | Unset = UNSET
    pppoe_realm: None | str | Unset = UNSET
    s_tag: int | None | Unset = UNSET
    c_tag: int | None | Unset = UNSET
    status: DataProvisioningResultResultStatus | Unset = UNSET
    handoff: None | str | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        order_number = self.order_number

        delivery_mode: str | Unset = UNSET
        if not isinstance(self.delivery_mode, Unset):
            delivery_mode = self.delivery_mode


        protocol: str | Unset = UNSET
        if not isinstance(self.protocol, Unset):
            protocol = self.protocol


        static_ip: bool | None | Unset
        if isinstance(self.static_ip, Unset):
            static_ip = UNSET
        else:
            static_ip = self.static_ip

        ipv6: bool | None | Unset
        if isinstance(self.ipv6, Unset):
            ipv6 = UNSET
        else:
            ipv6 = self.ipv6

        pppoe_username: None | str | Unset
        if isinstance(self.pppoe_username, Unset):
            pppoe_username = UNSET
        else:
            pppoe_username = self.pppoe_username

        pppoe_realm: None | str | Unset
        if isinstance(self.pppoe_realm, Unset):
            pppoe_realm = UNSET
        else:
            pppoe_realm = self.pppoe_realm

        s_tag: int | None | Unset
        if isinstance(self.s_tag, Unset):
            s_tag = UNSET
        else:
            s_tag = self.s_tag

        c_tag: int | None | Unset
        if isinstance(self.c_tag, Unset):
            c_tag = UNSET
        else:
            c_tag = self.c_tag

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        handoff: None | str | Unset
        if isinstance(self.handoff, Unset):
            handoff = UNSET
        else:
            handoff = self.handoff

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order_number is not UNSET:
            field_dict["orderNumber"] = order_number
        if delivery_mode is not UNSET:
            field_dict["deliveryMode"] = delivery_mode
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if static_ip is not UNSET:
            field_dict["staticIp"] = static_ip
        if ipv6 is not UNSET:
            field_dict["ipv6"] = ipv6
        if pppoe_username is not UNSET:
            field_dict["pppoeUsername"] = pppoe_username
        if pppoe_realm is not UNSET:
            field_dict["pppoeRealm"] = pppoe_realm
        if s_tag is not UNSET:
            field_dict["sTag"] = s_tag
        if c_tag is not UNSET:
            field_dict["cTag"] = c_tag
        if status is not UNSET:
            field_dict["status"] = status
        if handoff is not UNSET:
            field_dict["handoff"] = handoff
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        order_number = d.pop("orderNumber", UNSET)

        _delivery_mode = d.pop("deliveryMode", UNSET)
        delivery_mode: DataProvisioningResultResultDeliveryMode | Unset
        if isinstance(_delivery_mode,  Unset):
            delivery_mode = UNSET
        else:
            delivery_mode = check_data_provisioning_result_result_delivery_mode(_delivery_mode)




        _protocol = d.pop("protocol", UNSET)
        protocol: DataProvisioningResultResultProtocol | Unset
        if isinstance(_protocol,  Unset):
            protocol = UNSET
        else:
            protocol = check_data_provisioning_result_result_protocol(_protocol)




        def _parse_static_ip(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        static_ip = _parse_static_ip(d.pop("staticIp", UNSET))


        def _parse_ipv6(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ipv6 = _parse_ipv6(d.pop("ipv6", UNSET))


        def _parse_pppoe_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pppoe_username = _parse_pppoe_username(d.pop("pppoeUsername", UNSET))


        def _parse_pppoe_realm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pppoe_realm = _parse_pppoe_realm(d.pop("pppoeRealm", UNSET))


        def _parse_s_tag(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        s_tag = _parse_s_tag(d.pop("sTag", UNSET))


        def _parse_c_tag(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        c_tag = _parse_c_tag(d.pop("cTag", UNSET))


        _status = d.pop("status", UNSET)
        status: DataProvisioningResultResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_data_provisioning_result_result_status(_status)




        def _parse_handoff(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        handoff = _parse_handoff(d.pop("handoff", UNSET))


        warnings = cast(list[str], d.pop("warnings", UNSET))


        data_provisioning_result_result = cls(
            id=id,
            order_number=order_number,
            delivery_mode=delivery_mode,
            protocol=protocol,
            static_ip=static_ip,
            ipv6=ipv6,
            pppoe_username=pppoe_username,
            pppoe_realm=pppoe_realm,
            s_tag=s_tag,
            c_tag=c_tag,
            status=status,
            handoff=handoff,
            warnings=warnings,
        )


        data_provisioning_result_result.additional_properties = d
        return data_provisioning_result_result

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
