from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_bgp_session_export_policy_type_1 import check_transit_bgp_session_export_policy_type_1
from ..models.transit_bgp_session_export_policy_type_1 import TransitBgpSessionExportPolicyType1
from ..models.transit_bgp_session_export_policy_type_2_type_1 import check_transit_bgp_session_export_policy_type_2_type_1
from ..models.transit_bgp_session_export_policy_type_2_type_1 import TransitBgpSessionExportPolicyType2Type1
from ..models.transit_bgp_session_export_policy_type_3_type_1 import check_transit_bgp_session_export_policy_type_3_type_1
from ..models.transit_bgp_session_export_policy_type_3_type_1 import TransitBgpSessionExportPolicyType3Type1
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transit_bgp_session_live_type_0 import TransitBgpSessionLiveType0





T = TypeVar("T", bound="TransitBgpSession")



@_attrs_define
class TransitBgpSession:
    """ The BGP session of an IP transit service, as the portal's BGP card shows it. The password is not here: `POST
    /transit/services/{serviceNumber}/bgp-password` shows it, once.

        Attributes:
            service_number (str):  Example: IPT612021859279.
            local_asn (int): Our AS number, which your router peers with. Example: 150004.
            peer_asn (int): Your AS number. Example: 64500.
            as_set (None | str): The AS-SET we filter your routes on, or null when we filter on the prefixes you listed.
            export_policy (None | TransitBgpSessionExportPolicyType1 | TransitBgpSessionExportPolicyType2Type1 |
                TransitBgpSessionExportPolicyType3Type1): The routes we send you. `full` is the full table, `default` a default
                route only, `partial` our customers' and peering routes.
            max_prefix_v4 (int | None): The most IPv4 prefixes we accept from you before the session is shut.
            max_prefix_v6 (int | None): The most IPv6 prefixes we accept from you before the session is shut.
            local_address_v4 (None | str): Our end of the IPv4 link. Example: 192.0.2.1.
            peer_address_v4 (None | str): Your end of the IPv4 link. Example: 192.0.2.2.
            local_address_v6 (None | str):  Example: 2001:db8::1.
            peer_address_v6 (None | str):  Example: 2001:db8::2.
            has_password (bool): Whether the session has a password (TCP MD5).
            password_shown_at (datetime.datetime | None): When the password was shown, or null when it has not been yet. It
                is shown once.
            live (None | TransitBgpSessionLiveType0): Each session as our border last reported it, or null when the service
                is not on our border yet or its state cannot be read just now. When `prefixesAccepted` is below
                `prefixesReceived`, we are refusing some of the routes you send: check each has a route object under your ASN or
                AS-SET and is not RPKI invalid, then rebuild your filter with `POST /transit/services/{serviceNumber}/filter-
                rebuild`.
     """

    service_number: str
    local_asn: int
    peer_asn: int
    as_set: None | str
    export_policy: None | TransitBgpSessionExportPolicyType1 | TransitBgpSessionExportPolicyType2Type1 | TransitBgpSessionExportPolicyType3Type1
    max_prefix_v4: int | None
    max_prefix_v6: int | None
    local_address_v4: None | str
    peer_address_v4: None | str
    local_address_v6: None | str
    peer_address_v6: None | str
    has_password: bool
    password_shown_at: datetime.datetime | None
    live: None | TransitBgpSessionLiveType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_bgp_session_live_type_0 import TransitBgpSessionLiveType0 # noqa: PLC0415
        service_number = self.service_number

        local_asn = self.local_asn

        peer_asn = self.peer_asn

        as_set: None | str
        as_set = self.as_set

        export_policy: None | str
        if isinstance(self.export_policy, str):
            export_policy = self.export_policy
        elif isinstance(self.export_policy, str):
            export_policy = self.export_policy
        elif isinstance(self.export_policy, str):
            export_policy = self.export_policy
        else:
            export_policy = self.export_policy

        max_prefix_v4: int | None
        max_prefix_v4 = self.max_prefix_v4

        max_prefix_v6: int | None
        max_prefix_v6 = self.max_prefix_v6

        local_address_v4: None | str
        local_address_v4 = self.local_address_v4

        peer_address_v4: None | str
        peer_address_v4 = self.peer_address_v4

        local_address_v6: None | str
        local_address_v6 = self.local_address_v6

        peer_address_v6: None | str
        peer_address_v6 = self.peer_address_v6

        has_password = self.has_password

        password_shown_at: None | str
        if isinstance(self.password_shown_at, datetime.datetime):
            password_shown_at = self.password_shown_at.isoformat()
        else:
            password_shown_at = self.password_shown_at

        live: dict[str, Any] | None
        if isinstance(self.live, TransitBgpSessionLiveType0):
            live = self.live.to_dict()
        else:
            live = self.live


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "localAsn": local_asn,
            "peerAsn": peer_asn,
            "asSet": as_set,
            "exportPolicy": export_policy,
            "maxPrefixV4": max_prefix_v4,
            "maxPrefixV6": max_prefix_v6,
            "localAddressV4": local_address_v4,
            "peerAddressV4": peer_address_v4,
            "localAddressV6": local_address_v6,
            "peerAddressV6": peer_address_v6,
            "hasPassword": has_password,
            "passwordShownAt": password_shown_at,
            "live": live,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_bgp_session_live_type_0 import TransitBgpSessionLiveType0 # noqa: PLC0415
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        local_asn = d.pop("localAsn")

        peer_asn = d.pop("peerAsn")

        def _parse_as_set(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        as_set = _parse_as_set(d.pop("asSet"))


        def _parse_export_policy(data: object) -> None | TransitBgpSessionExportPolicyType1 | TransitBgpSessionExportPolicyType2Type1 | TransitBgpSessionExportPolicyType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                export_policy_type_1 = check_transit_bgp_session_export_policy_type_1(data)



                return export_policy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                export_policy_type_2_type_1 = check_transit_bgp_session_export_policy_type_2_type_1(data)



                return export_policy_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                export_policy_type_3_type_1 = check_transit_bgp_session_export_policy_type_3_type_1(data)



                return export_policy_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitBgpSessionExportPolicyType1 | TransitBgpSessionExportPolicyType2Type1 | TransitBgpSessionExportPolicyType3Type1, data)

        export_policy = _parse_export_policy(d.pop("exportPolicy"))


        def _parse_max_prefix_v4(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_prefix_v4 = _parse_max_prefix_v4(d.pop("maxPrefixV4"))


        def _parse_max_prefix_v6(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_prefix_v6 = _parse_max_prefix_v6(d.pop("maxPrefixV6"))


        def _parse_local_address_v4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        local_address_v4 = _parse_local_address_v4(d.pop("localAddressV4"))


        def _parse_peer_address_v4(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        peer_address_v4 = _parse_peer_address_v4(d.pop("peerAddressV4"))


        def _parse_local_address_v6(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        local_address_v6 = _parse_local_address_v6(d.pop("localAddressV6"))


        def _parse_peer_address_v6(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        peer_address_v6 = _parse_peer_address_v6(d.pop("peerAddressV6"))


        has_password = d.pop("hasPassword")

        def _parse_password_shown_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                password_shown_at_type_0 = datetime.datetime.fromisoformat(data)



                return password_shown_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        password_shown_at = _parse_password_shown_at(d.pop("passwordShownAt"))


        def _parse_live(data: object) -> None | TransitBgpSessionLiveType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                live_type_0 = TransitBgpSessionLiveType0.from_dict(data)



                return live_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitBgpSessionLiveType0, data)

        live = _parse_live(d.pop("live"))


        transit_bgp_session = cls(
            service_number=service_number,
            local_asn=local_asn,
            peer_asn=peer_asn,
            as_set=as_set,
            export_policy=export_policy,
            max_prefix_v4=max_prefix_v4,
            max_prefix_v6=max_prefix_v6,
            local_address_v4=local_address_v4,
            peer_address_v4=peer_address_v4,
            local_address_v6=local_address_v6,
            peer_address_v6=peer_address_v6,
            has_password=has_password,
            password_shown_at=password_shown_at,
            live=live,
        )


        transit_bgp_session.additional_properties = d
        return transit_bgp_session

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
