from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_teams_link_event_data_change import check_webhook_teams_link_event_data_change
from ..models.webhook_teams_link_event_data_change import WebhookTeamsLinkEventDataChange
from typing import cast

if TYPE_CHECKING:
  from ..models.teams_link import TeamsLink





T = TypeVar("T", bound="WebhookTeamsLinkEventData")



@_attrs_define
class WebhookTeamsLinkEventData:
    """ 
        Attributes:
            number (str): The mobile number, E.164 without `+`, as `GET /numbers/{number}/teams-links` takes it. Example:
                61485900001.
            change (WebhookTeamsLinkEventDataChange): `linked`: a link code was redeemed in Teams, making a new link or
                making an inactive one active again. `inactive`: the Teams user or the team removed the app, so the link gets
                nothing until it is linked again. `unlinked`: the link ended, from the portal, the API, our staff or Teams, or
                because the number left its service or moved to another end user.
            link (TeamsLink): A Microsoft Teams user or team channel a mobile number's SMS reach. A user gets each SMS in
                their chat with the CheckNetworks SMS app and replies there. A channel gets a thread for each number that texts
                in, and a reply in the thread is sent as an SMS.
     """

    number: str
    change: WebhookTeamsLinkEventDataChange
    link: TeamsLink
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.teams_link import TeamsLink # noqa: PLC0415
        number = self.number

        change: str = self.change

        link = self.link.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "number": number,
            "change": change,
            "link": link,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teams_link import TeamsLink # noqa: PLC0415
        d = dict(src_dict)
        number = d.pop("number")

        change = check_webhook_teams_link_event_data_change(d.pop("change"))




        link = TeamsLink.from_dict(d.pop("link"))




        webhook_teams_link_event_data = cls(
            number=number,
            change=change,
            link=link,
        )


        webhook_teams_link_event_data.additional_properties = d
        return webhook_teams_link_event_data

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
