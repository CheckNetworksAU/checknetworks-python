from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transit_bgp_session_live_type_0_sessions_item import TransitBgpSessionLiveType0SessionsItem





T = TypeVar("T", bound="TransitBgpSessionLiveType0")



@_attrs_define
class TransitBgpSessionLiveType0:
    """ Each session as our border last reported it, or null when the service is not on our border yet or its state cannot
    be read just now. When `prefixesAccepted` is below `prefixesReceived`, we are refusing some of the routes you send:
    check each has a route object under your ASN or AS-SET and is not RPKI invalid, then rebuild your filter with `POST
    /transit/services/{serviceNumber}/filter-rebuild`.

        Attributes:
            reported_at (datetime.datetime | None): When our border last reported, or null when it never has.
            stale (bool): True when the border's last report failed, so the figures are the last known ones.
            sessions (list[TransitBgpSessionLiveType0SessionsItem]):
     """

    reported_at: datetime.datetime | None
    stale: bool
    sessions: list[TransitBgpSessionLiveType0SessionsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_bgp_session_live_type_0_sessions_item import TransitBgpSessionLiveType0SessionsItem # noqa: PLC0415
        reported_at: None | str
        if isinstance(self.reported_at, datetime.datetime):
            reported_at = self.reported_at.isoformat()
        else:
            reported_at = self.reported_at

        stale = self.stale

        sessions = []
        for sessions_item_data in self.sessions:
            sessions_item = sessions_item_data.to_dict()
            sessions.append(sessions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reportedAt": reported_at,
            "stale": stale,
            "sessions": sessions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_bgp_session_live_type_0_sessions_item import TransitBgpSessionLiveType0SessionsItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_reported_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reported_at_type_0 = datetime.datetime.fromisoformat(data)



                return reported_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        reported_at = _parse_reported_at(d.pop("reportedAt"))


        stale = d.pop("stale")

        sessions = []
        _sessions = d.pop("sessions")
        for sessions_item_data in (_sessions):
            sessions_item = TransitBgpSessionLiveType0SessionsItem.from_dict(sessions_item_data)



            sessions.append(sessions_item)


        transit_bgp_session_live_type_0 = cls(
            reported_at=reported_at,
            stale=stale,
            sessions=sessions,
        )


        transit_bgp_session_live_type_0.additional_properties = d
        return transit_bgp_session_live_type_0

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
