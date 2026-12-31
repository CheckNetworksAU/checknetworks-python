from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SipAgentType0")



@_attrs_define
class SipAgentType0:
    """ How an `ai_agent` route reaches your AI agent. `routeTarget` is the agent's SIP address. TLS and SRTP are on unless
    you send them as false, and transfers are off unless you send `allowTransfers` as true. The login is only for an
    agent that asks for one. Null on every other route type.

        Attributes:
            tls (bool | Unset): Whether the call's signalling is encrypted, with TLS. Default: True. Example: True.
            srtp (bool | Unset): Whether the call's audio is encrypted, with SRTP. It needs `tls`: true beside `tls` false
                is a `422`. Default: True. Example: True.
            allow_transfers (bool | Unset): Whether the agent can transfer the caller to a phone number with a SIP REFER,
                billed as a divert. When it is false we refuse the transfer and the caller stays with the agent. A transfer to
                000, 112 or 106 connects either way. Leave it out and it is false, so send it with each update. Sending true is
                a `422` if we have turned off AI agent transfers for your account, and it then reads as false. Default: False.
                Example: False.
            username (None | str | Unset): The login the agent asks for. Left out or null, the route has no login, and one
                it had is removed. Example: acme-voice.
            realm (None | str | Unset): The realm the login is for. Null for the host of the SIP address, which is right for
                most agents.
            password (str | Unset): The login's password. A read never returns it. Leave it out to keep the one this
                number's routing has for the same host. A new login, or a SIP address with a new host, needs it. Example:
                a-long-random-password.
            password_set (bool | Unset): Whether the route has a password.
            message_id (None | Unset | UUID): A recording to play to the caller, in full, before the call is connected to
                the agent. Upload it with `POST /route-messages`. The call is answered when the message starts. Leave it out and
                no message plays, so send it with each update. Example: 5b0e3c52-6a0c-4d0f-9f0e-2b7c1d9a4e11.
     """

    tls: bool | Unset = True
    srtp: bool | Unset = True
    allow_transfers: bool | Unset = False
    username: None | str | Unset = UNSET
    realm: None | str | Unset = UNSET
    password: str | Unset = UNSET
    password_set: bool | Unset = UNSET
    message_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        tls = self.tls

        srtp = self.srtp

        allow_transfers = self.allow_transfers

        username: None | str | Unset
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        realm: None | str | Unset
        if isinstance(self.realm, Unset):
            realm = UNSET
        else:
            realm = self.realm

        password = self.password

        password_set = self.password_set

        message_id: None | str | Unset
        if isinstance(self.message_id, Unset):
            message_id = UNSET
        elif isinstance(self.message_id, UUID):
            message_id = str(self.message_id)
        else:
            message_id = self.message_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if tls is not UNSET:
            field_dict["tls"] = tls
        if srtp is not UNSET:
            field_dict["srtp"] = srtp
        if allow_transfers is not UNSET:
            field_dict["allowTransfers"] = allow_transfers
        if username is not UNSET:
            field_dict["username"] = username
        if realm is not UNSET:
            field_dict["realm"] = realm
        if password is not UNSET:
            field_dict["password"] = password
        if password_set is not UNSET:
            field_dict["passwordSet"] = password_set
        if message_id is not UNSET:
            field_dict["messageId"] = message_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tls = d.pop("tls", UNSET)

        srtp = d.pop("srtp", UNSET)

        allow_transfers = d.pop("allowTransfers", UNSET)

        def _parse_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        username = _parse_username(d.pop("username", UNSET))


        def _parse_realm(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        realm = _parse_realm(d.pop("realm", UNSET))


        password = d.pop("password", UNSET)

        password_set = d.pop("passwordSet", UNSET)

        def _parse_message_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                message_id_type_0 = UUID(data)



                return message_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        message_id = _parse_message_id(d.pop("messageId", UNSET))


        sip_agent_type_0 = cls(
            tls=tls,
            srtp=srtp,
            allow_transfers=allow_transfers,
            username=username,
            realm=realm,
            password=password,
            password_set=password_set,
            message_id=message_id,
        )


        sip_agent_type_0.additional_properties = d
        return sip_agent_type_0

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
