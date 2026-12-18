from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="TransitServiceStatusSessionsItem")



@_attrs_define
class TransitServiceStatusSessionsItem:
    """ 
        Attributes:
            peer_address (str): Your end of the session. Example: 192.0.2.2.
            address_family (None | str): The address family, `ipv4` or `ipv6`. Null when our border does not report the
                session. Example: ipv4.
            state (None | str): The session's state. `Established` is up. Anything else, such as `Active`, `Idle` or `Down`,
                is not. Null when our border does not report the session. Example: Established.
            uptime (None | str): How long the session has been in its state, as our border reports it. Example: 3d04h12m.
            prefixes_received (int | None): How many routes you are sending us on the session. Example: 5.
            prefixes_accepted (int | None): How many of them passed your filter and we accept. Example: 5.
     """

    peer_address: str
    address_family: None | str
    state: None | str
    uptime: None | str
    prefixes_received: int | None
    prefixes_accepted: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        peer_address = self.peer_address

        address_family: None | str
        address_family = self.address_family

        state: None | str
        state = self.state

        uptime: None | str
        uptime = self.uptime

        prefixes_received: int | None
        prefixes_received = self.prefixes_received

        prefixes_accepted: int | None
        prefixes_accepted = self.prefixes_accepted


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "peerAddress": peer_address,
            "addressFamily": address_family,
            "state": state,
            "uptime": uptime,
            "prefixesReceived": prefixes_received,
            "prefixesAccepted": prefixes_accepted,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        peer_address = d.pop("peerAddress")

        def _parse_address_family(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address_family = _parse_address_family(d.pop("addressFamily"))


        def _parse_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        state = _parse_state(d.pop("state"))


        def _parse_uptime(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        uptime = _parse_uptime(d.pop("uptime"))


        def _parse_prefixes_received(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        prefixes_received = _parse_prefixes_received(d.pop("prefixesReceived"))


        def _parse_prefixes_accepted(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        prefixes_accepted = _parse_prefixes_accepted(d.pop("prefixesAccepted"))


        transit_service_status_sessions_item = cls(
            peer_address=peer_address,
            address_family=address_family,
            state=state,
            uptime=uptime,
            prefixes_received=prefixes_received,
            prefixes_accepted=prefixes_accepted,
        )


        transit_service_status_sessions_item.additional_properties = d
        return transit_service_status_sessions_item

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
