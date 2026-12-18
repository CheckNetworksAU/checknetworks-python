from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.data_radius_user_authentication import check_data_radius_user_authentication
from ..models.data_radius_user_authentication import DataRadiusUserAuthentication
from ..models.data_radius_user_detail_source import check_data_radius_user_detail_source
from ..models.data_radius_user_detail_source import DataRadiusUserDetailSource
from ..models.data_radius_user_ipv_4_type_type_1 import check_data_radius_user_ipv_4_type_type_1
from ..models.data_radius_user_ipv_4_type_type_1 import DataRadiusUserIpv4TypeType1
from ..models.data_radius_user_ipv_4_type_type_2_type_1 import check_data_radius_user_ipv_4_type_type_2_type_1
from ..models.data_radius_user_ipv_4_type_type_2_type_1 import DataRadiusUserIpv4TypeType2Type1
from ..models.data_radius_user_ipv_4_type_type_3_type_1 import check_data_radius_user_ipv_4_type_type_3_type_1
from ..models.data_radius_user_ipv_4_type_type_3_type_1 import DataRadiusUserIpv4TypeType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.data_radius_user_last_authentication_type_0 import DataRadiusUserLastAuthenticationType0
  from ..models.data_radius_user_recent_dropouts_type_0 import DataRadiusUserRecentDropoutsType0





T = TypeVar("T", bound="DataRadiusUser")



@_attrs_define
class DataRadiusUser:
    """ A RADIUS user. There is one per service.

        Attributes:
            id (str | Unset): The RADIUS user reference. Example: USR123456789011.
            href (str | Unset): Link to this user on the Check Networks API. Example:
                https://api.checknetworks.com.au/data/radius/USR123456789011.
            username (str | Unset): The username the service authenticates with. Example: smith-family@example.net.au.
            realm (None | str | Unset): The realm the username sits in. Null where the service authenticates on its access
                circuit rather than a login. Example: example.net.au.
            authentication (DataRadiusUserAuthentication | Unset): How the service authenticates. An IPoE service has no
                password. The access circuit is the identity.
            service_id (None | str | Unset): The service this user belongs to. Example: AVC000248080281.
            detail_source (DataRadiusUserDetailSource | Unset): Whose RADIUS authenticates the service, and so where the
                detail below comes from. `checknetworks` is our own RADIUS. For some services the detail is read live on every
                request. `carrier` is another carrier's RADIUS. We cannot read it, so the detail is unavailable. `handoff` means
                the service is handed to you at layer 2 on your interconnect and never logs on to our RADIUS. There is no detail
                and `online` is null.
            detail_available (bool | Unset): False when we could not read the detail, because a live read failed or the
                carrier's RADIUS cannot be read. The detail fields are then null. The rest of the record is still given.
            online (bool | None | Unset): Whether the user has a session up right now. Null when the detail is unavailable.
            ip_address (None | str | Unset): The IPv4 address assigned to the service. Behind CGNAT this is the inner
                100.64.0.0/10 address. See `publicAddress`. Example: 100.67.16.96.
            static_ip (bool | None | Unset): Whether the IPv4 address is static.
            ipv_4_type (DataRadiusUserIpv4TypeType1 | DataRadiusUserIpv4TypeType2Type1 | DataRadiusUserIpv4TypeType3Type1 |
                None | Unset): The IPv4 address type: `cgnat` (shared, behind carrier-grade NAT), `dynamic` (public, can change
                on reconnect) or `static`. Null when it is not known. Example: cgnat.
            public_address (None | str | Unset): The shared public IPv4 address, when the service is behind CGNAT. Null for
                a service with its own public address. Example: 103.133.55.96.
            public_port_range (None | str | Unset): The ports of `publicAddress` this service holds, when behind CGNAT.
                Example: 16384-17407.
            ipv_6_address (None | str | Unset): The IPv6 WAN address. On our own RADIUS the service gets a WAN /64 instead,
                shown here in CIDR form. Example: 2405:e180:c001:d049::1.
            ipv_6_delegated_prefix (None | str | Unset): The IPv6 prefix delegated to the service's router. Example:
                2405:e180:c1d0:4900::/56.
            last_authentication (DataRadiusUserLastAuthenticationType0 | None | Unset): The latest authentication. Null when
                none is recorded.
            recent_dropouts (DataRadiusUserRecentDropoutsType0 | None | Unset): Sessions that ended within the recent window
                of five days.
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    username: str | Unset = UNSET
    realm: None | str | Unset = UNSET
    authentication: DataRadiusUserAuthentication | Unset = UNSET
    service_id: None | str | Unset = UNSET
    detail_source: DataRadiusUserDetailSource | Unset = UNSET
    detail_available: bool | Unset = UNSET
    online: bool | None | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    static_ip: bool | None | Unset = UNSET
    ipv_4_type: DataRadiusUserIpv4TypeType1 | DataRadiusUserIpv4TypeType2Type1 | DataRadiusUserIpv4TypeType3Type1 | None | Unset = UNSET
    public_address: None | str | Unset = UNSET
    public_port_range: None | str | Unset = UNSET
    ipv_6_address: None | str | Unset = UNSET
    ipv_6_delegated_prefix: None | str | Unset = UNSET
    last_authentication: DataRadiusUserLastAuthenticationType0 | None | Unset = UNSET
    recent_dropouts: DataRadiusUserRecentDropoutsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_radius_user_last_authentication_type_0 import DataRadiusUserLastAuthenticationType0 # noqa: PLC0415
        from ..models.data_radius_user_recent_dropouts_type_0 import DataRadiusUserRecentDropoutsType0 # noqa: PLC0415
        id = self.id

        href = self.href

        username = self.username

        realm: None | str | Unset
        if isinstance(self.realm, Unset):
            realm = UNSET
        else:
            realm = self.realm

        authentication: str | Unset = UNSET
        if not isinstance(self.authentication, Unset):
            authentication = self.authentication


        service_id: None | str | Unset
        if isinstance(self.service_id, Unset):
            service_id = UNSET
        else:
            service_id = self.service_id

        detail_source: str | Unset = UNSET
        if not isinstance(self.detail_source, Unset):
            detail_source = self.detail_source


        detail_available = self.detail_available

        online: bool | None | Unset
        if isinstance(self.online, Unset):
            online = UNSET
        else:
            online = self.online

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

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

        public_address: None | str | Unset
        if isinstance(self.public_address, Unset):
            public_address = UNSET
        else:
            public_address = self.public_address

        public_port_range: None | str | Unset
        if isinstance(self.public_port_range, Unset):
            public_port_range = UNSET
        else:
            public_port_range = self.public_port_range

        ipv_6_address: None | str | Unset
        if isinstance(self.ipv_6_address, Unset):
            ipv_6_address = UNSET
        else:
            ipv_6_address = self.ipv_6_address

        ipv_6_delegated_prefix: None | str | Unset
        if isinstance(self.ipv_6_delegated_prefix, Unset):
            ipv_6_delegated_prefix = UNSET
        else:
            ipv_6_delegated_prefix = self.ipv_6_delegated_prefix

        last_authentication: dict[str, Any] | None | Unset
        if isinstance(self.last_authentication, Unset):
            last_authentication = UNSET
        elif isinstance(self.last_authentication, DataRadiusUserLastAuthenticationType0):
            last_authentication = self.last_authentication.to_dict()
        else:
            last_authentication = self.last_authentication

        recent_dropouts: dict[str, Any] | None | Unset
        if isinstance(self.recent_dropouts, Unset):
            recent_dropouts = UNSET
        elif isinstance(self.recent_dropouts, DataRadiusUserRecentDropoutsType0):
            recent_dropouts = self.recent_dropouts.to_dict()
        else:
            recent_dropouts = self.recent_dropouts


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if username is not UNSET:
            field_dict["username"] = username
        if realm is not UNSET:
            field_dict["realm"] = realm
        if authentication is not UNSET:
            field_dict["authentication"] = authentication
        if service_id is not UNSET:
            field_dict["serviceId"] = service_id
        if detail_source is not UNSET:
            field_dict["detailSource"] = detail_source
        if detail_available is not UNSET:
            field_dict["detailAvailable"] = detail_available
        if online is not UNSET:
            field_dict["online"] = online
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if static_ip is not UNSET:
            field_dict["staticIp"] = static_ip
        if ipv_4_type is not UNSET:
            field_dict["ipv4Type"] = ipv_4_type
        if public_address is not UNSET:
            field_dict["publicAddress"] = public_address
        if public_port_range is not UNSET:
            field_dict["publicPortRange"] = public_port_range
        if ipv_6_address is not UNSET:
            field_dict["ipv6Address"] = ipv_6_address
        if ipv_6_delegated_prefix is not UNSET:
            field_dict["ipv6DelegatedPrefix"] = ipv_6_delegated_prefix
        if last_authentication is not UNSET:
            field_dict["lastAuthentication"] = last_authentication
        if recent_dropouts is not UNSET:
            field_dict["recentDropouts"] = recent_dropouts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_radius_user_last_authentication_type_0 import DataRadiusUserLastAuthenticationType0 # noqa: PLC0415
        from ..models.data_radius_user_recent_dropouts_type_0 import DataRadiusUserRecentDropoutsType0 # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        username = d.pop("username", UNSET)

        def _parse_realm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        realm = _parse_realm(d.pop("realm", UNSET))


        _authentication = d.pop("authentication", UNSET)
        authentication: DataRadiusUserAuthentication | Unset
        if isinstance(_authentication,  Unset):
            authentication = UNSET
        else:
            authentication = check_data_radius_user_authentication(_authentication)




        def _parse_service_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_id = _parse_service_id(d.pop("serviceId", UNSET))


        _detail_source = d.pop("detailSource", UNSET)
        detail_source: DataRadiusUserDetailSource | Unset
        if isinstance(_detail_source,  Unset):
            detail_source = UNSET
        else:
            detail_source = check_data_radius_user_detail_source(_detail_source)




        detail_available = d.pop("detailAvailable", UNSET)

        def _parse_online(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        online = _parse_online(d.pop("online", UNSET))


        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ipAddress", UNSET))


        def _parse_static_ip(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        static_ip = _parse_static_ip(d.pop("staticIp", UNSET))


        def _parse_ipv_4_type(data: object) -> DataRadiusUserIpv4TypeType1 | DataRadiusUserIpv4TypeType2Type1 | DataRadiusUserIpv4TypeType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_1 = check_data_radius_user_ipv_4_type_type_1(data)



                return ipv_4_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_2_type_1 = check_data_radius_user_ipv_4_type_type_2_type_1(data)



                return ipv_4_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ipv_4_type_type_3_type_1 = check_data_radius_user_ipv_4_type_type_3_type_1(data)



                return ipv_4_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataRadiusUserIpv4TypeType1 | DataRadiusUserIpv4TypeType2Type1 | DataRadiusUserIpv4TypeType3Type1 | None | Unset, data)

        ipv_4_type = _parse_ipv_4_type(d.pop("ipv4Type", UNSET))


        def _parse_public_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_address = _parse_public_address(d.pop("publicAddress", UNSET))


        def _parse_public_port_range(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        public_port_range = _parse_public_port_range(d.pop("publicPortRange", UNSET))


        def _parse_ipv_6_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ipv_6_address = _parse_ipv_6_address(d.pop("ipv6Address", UNSET))


        def _parse_ipv_6_delegated_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ipv_6_delegated_prefix = _parse_ipv_6_delegated_prefix(d.pop("ipv6DelegatedPrefix", UNSET))


        def _parse_last_authentication(data: object) -> DataRadiusUserLastAuthenticationType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_authentication_type_0 = DataRadiusUserLastAuthenticationType0.from_dict(data)



                return last_authentication_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataRadiusUserLastAuthenticationType0 | None | Unset, data)

        last_authentication = _parse_last_authentication(d.pop("lastAuthentication", UNSET))


        def _parse_recent_dropouts(data: object) -> DataRadiusUserRecentDropoutsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recent_dropouts_type_0 = DataRadiusUserRecentDropoutsType0.from_dict(data)



                return recent_dropouts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataRadiusUserRecentDropoutsType0 | None | Unset, data)

        recent_dropouts = _parse_recent_dropouts(d.pop("recentDropouts", UNSET))


        data_radius_user = cls(
            id=id,
            href=href,
            username=username,
            realm=realm,
            authentication=authentication,
            service_id=service_id,
            detail_source=detail_source,
            detail_available=detail_available,
            online=online,
            ip_address=ip_address,
            static_ip=static_ip,
            ipv_4_type=ipv_4_type,
            public_address=public_address,
            public_port_range=public_port_range,
            ipv_6_address=ipv_6_address,
            ipv_6_delegated_prefix=ipv_6_delegated_prefix,
            last_authentication=last_authentication,
            recent_dropouts=recent_dropouts,
        )


        data_radius_user.additional_properties = d
        return data_radius_user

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
