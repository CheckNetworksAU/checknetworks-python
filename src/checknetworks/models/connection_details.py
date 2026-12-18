from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.connection_details_dtmf_mode import check_connection_details_dtmf_mode
from ..models.connection_details_dtmf_mode import ConnectionDetailsDtmfMode
from ..models.trunk_number_format import check_trunk_number_format
from ..models.trunk_number_format import TrunkNumberFormat
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.trunk_inbound_target import TrunkInboundTarget





T = TypeVar("T", bound="ConnectionDetails")



@_attrs_define
class ConnectionDetails:
    """ What a PBX, ATA or phone needs to connect to a trunk or Residential Line, as the portal's Trunk Configuration panel
    shows it.

        Attributes:
            registrar (None | str): The host name the device registers to and sends calls to. Example:
                sip.checknetworks.com.au.
            udp_tcp_port (int): The SIP port for UDP and TCP. Example: 5060.
            tls_port (int): The SIP port for TLS. Example: 5061.
            srtp_required (bool): Whether SRTP is required. When it is, the device must use TLS on `tlsPort`.
            codecs (list[str]): The codecs offered, in preference order. Example: ['PCMA', 'PCMU', 'G722'].
            dtmf_mode (ConnectionDetailsDtmfMode): How DTMF digits travel between the network and the device.
            dtmf_warning (None | str): A warning when `dtmfMode` is `inband`, which loses digits on some calls. Null
                otherwise.
            number_format (TrunkNumberFormat): How an Australian number is written on calls delivered to a trunk. `national`
                is `0` plus the national number (`0755501234`). `international` is the international number with a plus
                (`+61755501234`). `internationalDigits` is the international digits only, with no plus (`61755501234`). Example:
                international.
            inbound_warning (None | str): A warning when numbers route to the trunk but nothing can reach it: it has no SIP
                credential to register with and no `inboundTargets`. The route is kept; calls to those numbers run the number's
                failover. Null otherwise.
            inbound_targets (list[TrunkInboundTarget]): Where inbound calls go when the trunk does not register, in the
                order they are tried. A registered trunk takes its calls on its registration. Set with `PUT
                /trunks/{username}/inbound-targets`. Always empty on a Residential Line.
            allow_list (list[str] | Unset): The addresses to allow through your firewall, read from DNS. Returned by the
                single read only (`GET /trunks/{username}` or `GET /residential-lines/{username}`), not on a list. Empty when
                DNS could not be read. Example: ['203.0.113.20', '203.0.113.21'].
     """

    registrar: None | str
    udp_tcp_port: int
    tls_port: int
    srtp_required: bool
    codecs: list[str]
    dtmf_mode: ConnectionDetailsDtmfMode
    dtmf_warning: None | str
    number_format: TrunkNumberFormat
    inbound_warning: None | str
    inbound_targets: list[TrunkInboundTarget]
    allow_list: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.trunk_inbound_target import TrunkInboundTarget # noqa: PLC0415
        registrar: None | str
        registrar = self.registrar

        udp_tcp_port = self.udp_tcp_port

        tls_port = self.tls_port

        srtp_required = self.srtp_required

        codecs = self.codecs



        dtmf_mode: str = self.dtmf_mode

        dtmf_warning: None | str
        dtmf_warning = self.dtmf_warning

        number_format: str = self.number_format

        inbound_warning: None | str
        inbound_warning = self.inbound_warning

        inbound_targets = []
        for inbound_targets_item_data in self.inbound_targets:
            inbound_targets_item = inbound_targets_item_data.to_dict()
            inbound_targets.append(inbound_targets_item)



        allow_list: list[str] | Unset = UNSET
        if not isinstance(self.allow_list, Unset):
            allow_list = self.allow_list




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "registrar": registrar,
            "udpTcpPort": udp_tcp_port,
            "tlsPort": tls_port,
            "srtpRequired": srtp_required,
            "codecs": codecs,
            "dtmfMode": dtmf_mode,
            "dtmfWarning": dtmf_warning,
            "numberFormat": number_format,
            "inboundWarning": inbound_warning,
            "inboundTargets": inbound_targets,
        })
        if allow_list is not UNSET:
            field_dict["allowList"] = allow_list

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trunk_inbound_target import TrunkInboundTarget # noqa: PLC0415
        d = dict(src_dict)
        def _parse_registrar(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        registrar = _parse_registrar(d.pop("registrar"))


        udp_tcp_port = d.pop("udpTcpPort")

        tls_port = d.pop("tlsPort")

        srtp_required = d.pop("srtpRequired")

        codecs = cast(list[str], d.pop("codecs"))


        dtmf_mode = check_connection_details_dtmf_mode(d.pop("dtmfMode"))




        def _parse_dtmf_warning(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dtmf_warning = _parse_dtmf_warning(d.pop("dtmfWarning"))


        number_format = check_trunk_number_format(d.pop("numberFormat"))




        def _parse_inbound_warning(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        inbound_warning = _parse_inbound_warning(d.pop("inboundWarning"))


        inbound_targets = []
        _inbound_targets = d.pop("inboundTargets")
        for inbound_targets_item_data in (_inbound_targets):
            inbound_targets_item = TrunkInboundTarget.from_dict(inbound_targets_item_data)



            inbound_targets.append(inbound_targets_item)


        allow_list = cast(list[str], d.pop("allowList", UNSET))


        connection_details = cls(
            registrar=registrar,
            udp_tcp_port=udp_tcp_port,
            tls_port=tls_port,
            srtp_required=srtp_required,
            codecs=codecs,
            dtmf_mode=dtmf_mode,
            dtmf_warning=dtmf_warning,
            number_format=number_format,
            inbound_warning=inbound_warning,
            inbound_targets=inbound_targets,
            allow_list=allow_list,
        )


        connection_details.additional_properties = d
        return connection_details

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
