from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.transit_bgp_session_live_type_0_sessions_item_state_type_1 import check_transit_bgp_session_live_type_0_sessions_item_state_type_1
from ..models.transit_bgp_session_live_type_0_sessions_item_state_type_1 import TransitBgpSessionLiveType0SessionsItemStateType1
from ..models.transit_bgp_session_live_type_0_sessions_item_state_type_2_type_1 import check_transit_bgp_session_live_type_0_sessions_item_state_type_2_type_1
from ..models.transit_bgp_session_live_type_0_sessions_item_state_type_2_type_1 import TransitBgpSessionLiveType0SessionsItemStateType2Type1
from ..models.transit_bgp_session_live_type_0_sessions_item_state_type_3_type_1 import check_transit_bgp_session_live_type_0_sessions_item_state_type_3_type_1
from ..models.transit_bgp_session_live_type_0_sessions_item_state_type_3_type_1 import TransitBgpSessionLiveType0SessionsItemStateType3Type1
from typing import cast






T = TypeVar("T", bound="TransitBgpSessionLiveType0SessionsItem")



@_attrs_define
class TransitBgpSessionLiveType0SessionsItem:
    """ 
        Attributes:
            peer_address (str): Your end of the session. Example: 192.0.2.2.
            address_family (None | str): The address family, `ipv4` or `ipv6`; null when the border does not report the
                session. Example: ipv4.
            state (None | TransitBgpSessionLiveType0SessionsItemStateType1 |
                TransitBgpSessionLiveType0SessionsItemStateType2Type1 | TransitBgpSessionLiveType0SessionsItemStateType3Type1):
                The session's state; null when the border does not report it.
            prefixes_received (int | None): How many routes you are sending us on the session. Example: 5.
            prefixes_accepted (int | None): How many of them passed your filter and we accept. Example: 5.
     """

    peer_address: str
    address_family: None | str
    state: None | TransitBgpSessionLiveType0SessionsItemStateType1 | TransitBgpSessionLiveType0SessionsItemStateType2Type1 | TransitBgpSessionLiveType0SessionsItemStateType3Type1
    prefixes_received: int | None
    prefixes_accepted: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        peer_address = self.peer_address

        address_family: None | str
        address_family = self.address_family

        state: None | str
        if isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        else:
            state = self.state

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


        def _parse_state(data: object) -> None | TransitBgpSessionLiveType0SessionsItemStateType1 | TransitBgpSessionLiveType0SessionsItemStateType2Type1 | TransitBgpSessionLiveType0SessionsItemStateType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_1 = check_transit_bgp_session_live_type_0_sessions_item_state_type_1(data)



                return state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_2_type_1 = check_transit_bgp_session_live_type_0_sessions_item_state_type_2_type_1(data)



                return state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_3_type_1 = check_transit_bgp_session_live_type_0_sessions_item_state_type_3_type_1(data)



                return state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitBgpSessionLiveType0SessionsItemStateType1 | TransitBgpSessionLiveType0SessionsItemStateType2Type1 | TransitBgpSessionLiveType0SessionsItemStateType3Type1, data)

        state = _parse_state(d.pop("state"))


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


        transit_bgp_session_live_type_0_sessions_item = cls(
            peer_address=peer_address,
            address_family=address_family,
            state=state,
            prefixes_received=prefixes_received,
            prefixes_accepted=prefixes_accepted,
        )


        transit_bgp_session_live_type_0_sessions_item.additional_properties = d
        return transit_bgp_session_live_type_0_sessions_item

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
