from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.teams_direct_routing_sites_item_verification_state_type_1 import check_teams_direct_routing_sites_item_verification_state_type_1
from ..models.teams_direct_routing_sites_item_verification_state_type_1 import TeamsDirectRoutingSitesItemVerificationStateType1
from ..models.teams_direct_routing_sites_item_verification_state_type_2_type_1 import check_teams_direct_routing_sites_item_verification_state_type_2_type_1
from ..models.teams_direct_routing_sites_item_verification_state_type_2_type_1 import TeamsDirectRoutingSitesItemVerificationStateType2Type1
from ..models.teams_direct_routing_sites_item_verification_state_type_3_type_1 import check_teams_direct_routing_sites_item_verification_state_type_3_type_1
from ..models.teams_direct_routing_sites_item_verification_state_type_3_type_1 import TeamsDirectRoutingSitesItemVerificationStateType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="TeamsDirectRoutingSitesItemVerification")



@_attrs_define
class TeamsDirectRoutingSitesItemVerification:
    """ The TXT value that verifies the domain in Microsoft 365, set with `PUT /teams-direct-
    routing/{label}/verification/{site}`, and whether we have published it yet.

        Attributes:
            value (None | str): The TXT value you sent. Null until you send one. Example: MS=ms12345678.
            state (None | TeamsDirectRoutingSitesItemVerificationStateType1 |
                TeamsDirectRoutingSitesItemVerificationStateType2Type1 |
                TeamsDirectRoutingSitesItemVerificationStateType3Type1): `pending` while we publish the value, `published` once
                it is live in DNS, and `failed` when publishing it failed. We try again by ourselves, and `error` says why.
                `removing` while the record is taken down. Null until you send a value.
            error (None | str | Unset): Why the last attempt to publish failed. Null otherwise.
            published_at (datetime.datetime | None | Unset): When the value went live in DNS. Null until then.
     """

    value: None | str
    state: None | TeamsDirectRoutingSitesItemVerificationStateType1 | TeamsDirectRoutingSitesItemVerificationStateType2Type1 | TeamsDirectRoutingSitesItemVerificationStateType3Type1
    error: None | str | Unset = UNSET
    published_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        value: None | str
        value = self.value

        state: None | str
        if isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        elif isinstance(self.state, str):
            state = self.state
        else:
            state = self.state

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        published_at: None | str | Unset
        if isinstance(self.published_at, Unset):
            published_at = UNSET
        elif isinstance(self.published_at, datetime.datetime):
            published_at = self.published_at.isoformat()
        else:
            published_at = self.published_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "state": state,
        })
        if error is not UNSET:
            field_dict["error"] = error
        if published_at is not UNSET:
            field_dict["publishedAt"] = published_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))


        def _parse_state(data: object) -> None | TeamsDirectRoutingSitesItemVerificationStateType1 | TeamsDirectRoutingSitesItemVerificationStateType2Type1 | TeamsDirectRoutingSitesItemVerificationStateType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_1 = check_teams_direct_routing_sites_item_verification_state_type_1(data)



                return state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_2_type_1 = check_teams_direct_routing_sites_item_verification_state_type_2_type_1(data)



                return state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                state_type_3_type_1 = check_teams_direct_routing_sites_item_verification_state_type_3_type_1(data)



                return state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamsDirectRoutingSitesItemVerificationStateType1 | TeamsDirectRoutingSitesItemVerificationStateType2Type1 | TeamsDirectRoutingSitesItemVerificationStateType3Type1, data)

        state = _parse_state(d.pop("state"))


        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))


        def _parse_published_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_at_type_0 = datetime.datetime.fromisoformat(data)



                return published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        published_at = _parse_published_at(d.pop("publishedAt", UNSET))


        teams_direct_routing_sites_item_verification = cls(
            value=value,
            state=state,
            error=error,
            published_at=published_at,
        )


        teams_direct_routing_sites_item_verification.additional_properties = d
        return teams_direct_routing_sites_item_verification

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
