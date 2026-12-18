from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.teams_link_kind import check_teams_link_kind
from ..models.teams_link_kind import TeamsLinkKind
from ..models.teams_link_status import check_teams_link_status
from ..models.teams_link_status import TeamsLinkStatus
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="TeamsLink")



@_attrs_define
class TeamsLink:
    """ A Microsoft Teams user or team channel a mobile number's SMS reach. A user gets each SMS in their chat with the
    CheckNetworks SMS app and replies there. A channel gets a thread for each number that texts in, and a reply in the
    thread is sent as an SMS.

        Attributes:
            id (UUID): The link's public id, for `DELETE /numbers/{number}/teams-links/{linkId}`. Example:
                6c2e8b1f-4d7a-4b39-a0e5-9f1d3c7b2a84.
            kind (TeamsLinkKind): A Teams user's chat with the app, or a team channel.
            status (TeamsLinkStatus): `active` gets each inbound SMS. `inactive` means the user or the team removed the app.
                It gets nothing until the same user or channel links again with a new code. An inactive user link still counts
                as the one user of a `single` number. `unlinked` appears only in the answer to the `DELETE` that ended it. The
                list leaves unlinked links out.
            user_name (None | str): The Teams user's display name. Null for a channel. Example: Alex Citizen.
            team_name (None | str): The team's name. Null for a user. Example: Front Desk.
            channel_name (None | str): The channel's name. Null for a user. Example: SMS Inbox.
            linked_at (datetime.datetime): When the code was redeemed in Teams. Example: 2026-12-09T01:15:42+00:00.
     """

    id: UUID
    kind: TeamsLinkKind
    status: TeamsLinkStatus
    user_name: None | str
    team_name: None | str
    channel_name: None | str
    linked_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind: str = self.kind

        status: str = self.status

        user_name: None | str
        user_name = self.user_name

        team_name: None | str
        team_name = self.team_name

        channel_name: None | str
        channel_name = self.channel_name

        linked_at = self.linked_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "status": status,
            "userName": user_name,
            "teamName": team_name,
            "channelName": channel_name,
            "linkedAt": linked_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = check_teams_link_kind(d.pop("kind"))




        status = check_teams_link_status(d.pop("status"))




        def _parse_user_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        user_name = _parse_user_name(d.pop("userName"))


        def _parse_team_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        team_name = _parse_team_name(d.pop("teamName"))


        def _parse_channel_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel_name = _parse_channel_name(d.pop("channelName"))


        linked_at = datetime.datetime.fromisoformat(d.pop("linkedAt"))




        teams_link = cls(
            id=id,
            kind=kind,
            status=status,
            user_name=user_name,
            team_name=team_name,
            channel_name=channel_name,
            linked_at=linked_at,
        )


        teams_link.additional_properties = d
        return teams_link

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
