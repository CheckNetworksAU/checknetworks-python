from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ping_response_200_result_environment import check_ping_response_200_result_environment
from ..models.ping_response_200_result_environment import PingResponse200ResultEnvironment
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.ping_response_200_result_build_type_0 import PingResponse200ResultBuildType0





T = TypeVar("T", bound="PingResponse200Result")



@_attrs_define
class PingResponse200Result:
    """ 
        Attributes:
            key_id (str): Your API Client's id, the `client_id` you requested the token with. Example:
                9d6b2c1e-4f3a-4b8e-9c2d-1a7e5f3b8c40.
            name (None | str): Your API Client's name, as set in the Wholesale Portal. Example: Provisioning Integration.
            scopes (list[str]): The scopes this token carries. A scope you requested but your Client is not allowed is not
                listed. Example: ['data:read', 'voice:read'].
            account_id (str): The account the key belongs to, its `clientNumber` on `GET /account`.
            ip (str): The address we saw this call come from, as your IP allowlist is checked against. Example:
                203.0.113.10.
            ip_allowlist_active (bool): Whether the key has an IP allowlist. When it does, only addresses on it may call or
                request tokens.
            environment (PingResponse200ResultEnvironment): Which environment answered. A production secret starts
                `cn_live_` and a sandbox one `cn_test_`.
            token_expires_at (datetime.datetime | None): When this token expires. Request a new one before then.
            build (None | PingResponse200ResultBuildType0): The release this environment is running. When we tell you a
                fault is fixed in a version, compare it with `version` here before you check again. Null if the environment does
                not run a numbered release.
     """

    key_id: str
    name: None | str
    scopes: list[str]
    account_id: str
    ip: str
    ip_allowlist_active: bool
    environment: PingResponse200ResultEnvironment
    token_expires_at: datetime.datetime | None
    build: None | PingResponse200ResultBuildType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ping_response_200_result_build_type_0 import PingResponse200ResultBuildType0 # noqa: PLC0415
        key_id = self.key_id

        name: None | str
        name = self.name

        scopes = self.scopes



        account_id = self.account_id

        ip = self.ip

        ip_allowlist_active = self.ip_allowlist_active

        environment: str = self.environment

        token_expires_at: None | str
        if isinstance(self.token_expires_at, datetime.datetime):
            token_expires_at = self.token_expires_at.isoformat()
        else:
            token_expires_at = self.token_expires_at

        build: dict[str, Any] | None
        if isinstance(self.build, PingResponse200ResultBuildType0):
            build = self.build.to_dict()
        else:
            build = self.build


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "keyId": key_id,
            "name": name,
            "scopes": scopes,
            "accountId": account_id,
            "ip": ip,
            "ipAllowlistActive": ip_allowlist_active,
            "environment": environment,
            "tokenExpiresAt": token_expires_at,
            "build": build,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ping_response_200_result_build_type_0 import PingResponse200ResultBuildType0 # noqa: PLC0415
        d = dict(src_dict)
        key_id = d.pop("keyId")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        scopes = cast(list[str], d.pop("scopes"))


        account_id = d.pop("accountId")

        ip = d.pop("ip")

        ip_allowlist_active = d.pop("ipAllowlistActive")

        environment = check_ping_response_200_result_environment(d.pop("environment"))




        def _parse_token_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                token_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return token_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        token_expires_at = _parse_token_expires_at(d.pop("tokenExpiresAt"))


        def _parse_build(data: object) -> None | PingResponse200ResultBuildType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                build_type_0 = PingResponse200ResultBuildType0.from_dict(data)



                return build_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PingResponse200ResultBuildType0, data)

        build = _parse_build(d.pop("build"))


        ping_response_200_result = cls(
            key_id=key_id,
            name=name,
            scopes=scopes,
            account_id=account_id,
            ip=ip,
            ip_allowlist_active=ip_allowlist_active,
            environment=environment,
            token_expires_at=token_expires_at,
            build=build,
        )


        ping_response_200_result.additional_properties = d
        return ping_response_200_result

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
