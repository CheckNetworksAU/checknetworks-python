from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_provisioning_record_delivery_mode import check_data_provisioning_record_delivery_mode
from ..models.data_provisioning_record_delivery_mode import DataProvisioningRecordDeliveryMode
from ..models.data_provisioning_record_ipv_4_type_type_1 import check_data_provisioning_record_ipv_4_type_type_1
from ..models.data_provisioning_record_ipv_4_type_type_1 import DataProvisioningRecordIpv4TypeType1
from ..models.data_provisioning_record_ipv_4_type_type_2_type_1 import check_data_provisioning_record_ipv_4_type_type_2_type_1
from ..models.data_provisioning_record_ipv_4_type_type_2_type_1 import DataProvisioningRecordIpv4TypeType2Type1
from ..models.data_provisioning_record_ipv_4_type_type_3_type_1 import check_data_provisioning_record_ipv_4_type_type_3_type_1
from ..models.data_provisioning_record_ipv_4_type_type_3_type_1 import DataProvisioningRecordIpv4TypeType3Type1
from ..models.data_provisioning_record_protocol import check_data_provisioning_record_protocol
from ..models.data_provisioning_record_protocol import DataProvisioningRecordProtocol
from ..models.data_provisioning_record_status import check_data_provisioning_record_status
from ..models.data_provisioning_record_status import DataProvisioningRecordStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DataProvisioningRecord")



@_attrs_define
class DataProvisioningRecord:
    """ A provisioning request: what was configured for a service, what we allocated for it, and whether it is live yet.

        Attributes:
            id (str | Unset): The provisioning request reference. Example: PRQ123456789011.
            href (str | Unset): Link to this provisioning request on the Check Networks API.
            order_id (None | str | Unset): The order this provisioning belongs to. Example: ORD010258996360.
            status (DataProvisioningRecordStatus | Unset): Pending while the carrier is still working the order. Complete
                once the service is built and everything below is final.
            delivery_mode (DataProvisioningRecordDeliveryMode | Unset): How the service is handed to you.
            protocol (DataProvisioningRecordProtocol | Unset): The Layer 3 session protocol. Null for Layer 2.
            static_ip (bool | None | Unset): Whether the service has a static public IPv4 address. Null for Layer 2.
            ipv_4_type (DataProvisioningRecordIpv4TypeType1 | DataProvisioningRecordIpv4TypeType2Type1 |
                DataProvisioningRecordIpv4TypeType3Type1 | None | Unset): The IPv4 type asked for: `cgnat`, `dynamic` (public,
                once we approve it) or `static`. Null for Layer 2. Example: cgnat.
            ipv6 (bool | None | Unset): Whether IPv6 is provisioned. Null for Layer 2.
            interconnect_id (None | Unset | UUID): Layer 2 only. The interconnect this service hands off on, as `GET
                /data/interconnects` names it.
            handoff (None | str | Unset): The same as `interconnectId`, kept for compatibility. Use `interconnectId`.
            s_tag (int | None | Unset): Layer 2 only. The outer VLAN.
            c_tag (int | None | Unset): Layer 2 only. The inner VLAN. While pending it is the one you chose or we gave you
                when you provisioned, and once complete the one the service carries. On a per-POI interconnect it is null until
                the service is built, then the carrier's inner tag.
            pppoe_username (None | str | Unset): PPPoE only. The login the CPE dials with, once it exists.
            service_id (None | str | Unset): The service this produced, as an AVC or OVC id, once assigned.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    order_id: None | str | Unset = UNSET
    status: DataProvisioningRecordStatus | Unset = UNSET
    delivery_mode: DataProvisioningRecordDeliveryMode | Unset = UNSET
    protocol: DataProvisioningRecordProtocol | Unset = UNSET
    static_ip: bool | None | Unset = UNSET
    ipv_4_type: DataProvisioningRecordIpv4TypeType1 | DataProvisioningRecordIpv4TypeType2Type1 | DataProvisioningRecordIpv4TypeType3Type1 | None | Unset = UNSET
    ipv6: bool | None | Unset = UNSET
    interconnect_id: None | Unset | UUID = UNSET
    handoff: None | str | Unset = UNSET
    s_tag: int | None | Unset = UNSET
    c_tag: int | None | Unset = UNSET
    pppoe_username: None | str | Unset = UNSET
    service_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        href = self.href

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        else:
            order_id = self.order_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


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

        ipv6: bool | None | Unset
        if isinstance(self.ipv6, Unset):
            ipv6 = UNSET
        else:
            ipv6 = self.ipv6

        interconnect_id: None | str | Unset
        if isinstance(self.interconnect_id, Unset):
            interconnect_id = UNSET
        elif isinstance(self.interconnect_id, UUID):
            interconnect_id = str(self.interconnect_id)
        else:
            interconnect_id = self.interconnect_id

        handoff: None | str | Unset
        if isinstance(self.handoff, Unset):
            handoff = UNSET
        else:
            handoff = self.handoff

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

        pppoe_username: None | str | Unset
        if isinstance(self.pppoe_username, Unset):
            pppoe_username = UNSET
        else:
            pppoe_username = self.pppoe_username

        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if status is not UNSET:
            field_dict["status"] = status
        if delivery_mode is not UNSET:
            field_dict["deliveryMode"] = delivery_mode
        if protocol is not UNSET:
            field_dict["protocol"] = protocol
        if static_ip is not UNSET:
            field_dict["staticIp"] = static_ip
        if ipv_4_type is not UNSET:
            field_dict["ipv4Type"] = ipv_4_type
        if ipv6 is not UNSET:
            field_dict["ipv6"] = ipv6
        if interconnect_id is not UNSET:
            field_dict["interconnectId"] = interconnect_id
        if handoff is not UNSET:
            field_dict["handoff"] = handoff
        if s_tag is not UNSET:
            field_dict["sTag"] = s_tag
        if c_tag is not UNSET:
            field_dict["cTag"] = c_tag
        if pppoe_username is not UNSET:
            field_dict["pppoeUsername"] = pppoe_username
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        def _parse_order_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        _status = d.pop("status", UNSET)
        status: DataProvisioningRecordStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_data_provisioning_record_status(_status)




        _delivery_mode = d.pop("deliveryMode", UNSET)
        delivery_mode: DataProvisioningRecordDeliveryMode | Unset
        if isinstance(_delivery_mode,  Unset):
            delivery_mode = UNSET
        else:
            delivery_mode = check_data_provisioning_record_delivery_mode(_delivery_mode)




        _protocol = d.pop("protocol", UNSET)
        protocol: DataProvisioningRecordProtocol | Unset
        if isinstance(_protocol,  Unset):
            protocol = UNSET
        else:
            protocol = check_data_provisioning_record_protocol(_protocol)




        def _parse_static_ip(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        static_ip = _parse_static_ip(d.pop("staticIp", UNSET))


        def _parse_ipv_4_type(data: object) -> DataProvisioningRecordIpv4TypeType1 | DataProvisioningRecordIpv4TypeType2Type1 | DataProvisioningRecordIpv4TypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_1 = check_data_provisioning_record_ipv_4_type_type_1(data)



                return ipv_4_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_2_type_1 = check_data_provisioning_record_ipv_4_type_type_2_type_1(data)



                return ipv_4_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_3_type_1 = check_data_provisioning_record_ipv_4_type_type_3_type_1(data)



                return ipv_4_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataProvisioningRecordIpv4TypeType1 | DataProvisioningRecordIpv4TypeType2Type1 | DataProvisioningRecordIpv4TypeType3Type1 | None | Unset, data)

        ipv_4_type = _parse_ipv_4_type(d.pop("ipv4Type", UNSET))


        def _parse_ipv6(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ipv6 = _parse_ipv6(d.pop("ipv6", UNSET))


        def _parse_interconnect_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                interconnect_id_type_0 = UUID(data)



                return interconnect_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        interconnect_id = _parse_interconnect_id(d.pop("interconnectId", UNSET))


        def _parse_handoff(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        handoff = _parse_handoff(d.pop("handoff", UNSET))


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


        def _parse_pppoe_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pppoe_username = _parse_pppoe_username(d.pop("pppoeUsername", UNSET))


        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        data_provisioning_record = cls(
            id=id,
            href=href,
            order_id=order_id,
            status=status,
            delivery_mode=delivery_mode,
            protocol=protocol,
            static_ip=static_ip,
            ipv_4_type=ipv_4_type,
            ipv6=ipv6,
            interconnect_id=interconnect_id,
            handoff=handoff,
            s_tag=s_tag,
            c_tag=c_tag,
            pppoe_username=pppoe_username,
            service_id=service_id,
        )


        data_provisioning_record.additional_properties = d
        return data_provisioning_record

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
