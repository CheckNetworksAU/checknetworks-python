from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.trunk_inbound_target_transport import check_trunk_inbound_target_transport
from ..models.trunk_inbound_target_transport import TrunkInboundTargetTransport
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TrunkInboundTarget")



@_attrs_define
class TrunkInboundTarget:
    """ One place a trunk's inbound calls are sent when the trunk does not register. Targets are tried in list order. We
    move to the next when one sends nothing back within 5 seconds or answers with a 5xx.

        Attributes:
            host (str): A public IPv4 or IPv6 address, or a host name. A host name is looked up when a call is sent.
                Private, CGNAT and reserved addresses are refused, and so is a host name that resolves to one when you save it.
                Example: sbc1.example.com.
            port (int | Unset): The SIP port. Defaults to 5060, or 5061 for TLS. Example: 5060.
            transport (TrunkInboundTargetTransport | Unset): How we send the call. With `tls` the target must present a
                certificate from a public certificate authority that matches `host`. Default: 'udp'.
     """

    host: str
    port: int | Unset = UNSET
    transport: TrunkInboundTargetTransport | Unset = 'udp'
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        host = self.host

        port = self.port

        transport: str | Unset = UNSET
        if not isinstance(self.transport, Unset):
            transport = self.transport



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "host": host,
        })
        if port is not UNSET:
            field_dict["port"] = port
        if transport is not UNSET:
            field_dict["transport"] = transport

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        host = d.pop("host")

        port = d.pop("port", UNSET)

        _transport = d.pop("transport", UNSET)
        transport: TrunkInboundTargetTransport | Unset
        if isinstance(_transport,  Unset):
            transport = UNSET
        else:
            transport = check_trunk_inbound_target_transport(_transport)




        trunk_inbound_target = cls(
            host=host,
            port=port,
            transport=transport,
        )


        trunk_inbound_target.additional_properties = d
        return trunk_inbound_target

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
