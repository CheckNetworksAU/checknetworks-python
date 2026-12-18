from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.transit_service_status_interface_type_0 import TransitServiceStatusInterfaceType0
  from ..models.transit_service_status_sessions_item import TransitServiceStatusSessionsItem





T = TypeVar("T", bound="TransitServiceStatus")



@_attrs_define
class TransitServiceStatus:
    """ An IP transit service's live status, as our border last reported it, the same as the portal's Live Status panel.

        Attributes:
            service_number (str):  Example: IPT612021859279.
            up (bool): Whether the service is up, as our monitoring sees it. False when our border has not reported, or its
                report is too old to trust.
            stale (bool): True when our border's last report failed, so the figures are the last known ones.
            reported_at (datetime.datetime | None): When our border last reported, or null when it never has.
            interface (None | TransitServiceStatusInterfaceType0): A static service's link to you on our border. Null on a
                BGP service, whose `sessions` say whether it is up, and when our border has not reported the link.
            sessions (list[TransitServiceStatusSessionsItem]): Each BGP session, one per address family. Empty on a static
                service, and on a BGP service before its session is set up. When `prefixesAccepted` is below `prefixesReceived`,
                we are refusing some of the routes you send: check each has a route object under your ASN or AS-SET and is not
                RPKI invalid, then rebuild your filter with `POST /transit/services/{serviceNumber}/filter-rebuild`.
     """

    service_number: str
    up: bool
    stale: bool
    reported_at: datetime.datetime | None
    interface: None | TransitServiceStatusInterfaceType0
    sessions: list[TransitServiceStatusSessionsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.transit_service_status_interface_type_0 import TransitServiceStatusInterfaceType0 # noqa: PLC0415
        from ..models.transit_service_status_sessions_item import TransitServiceStatusSessionsItem # noqa: PLC0415
        service_number = self.service_number

        up = self.up

        stale = self.stale

        reported_at: None | str
        if isinstance(self.reported_at, datetime.datetime):
            reported_at = self.reported_at.isoformat()
        else:
            reported_at = self.reported_at

        interface: dict[str, Any] | None
        if isinstance(self.interface, TransitServiceStatusInterfaceType0):
            interface = self.interface.to_dict()
        else:
            interface = self.interface

        sessions = []
        for sessions_item_data in self.sessions:
            sessions_item = sessions_item_data.to_dict()
            sessions.append(sessions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceNumber": service_number,
            "up": up,
            "stale": stale,
            "reportedAt": reported_at,
            "interface": interface,
            "sessions": sessions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.transit_service_status_interface_type_0 import TransitServiceStatusInterfaceType0 # noqa: PLC0415
        from ..models.transit_service_status_sessions_item import TransitServiceStatusSessionsItem # noqa: PLC0415
        d = dict(src_dict)
        service_number = d.pop("serviceNumber")

        up = d.pop("up")

        stale = d.pop("stale")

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


        def _parse_interface(data: object) -> None | TransitServiceStatusInterfaceType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                interface_type_0 = TransitServiceStatusInterfaceType0.from_dict(data)



                return interface_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransitServiceStatusInterfaceType0, data)

        interface = _parse_interface(d.pop("interface"))


        sessions = []
        _sessions = d.pop("sessions")
        for sessions_item_data in (_sessions):
            sessions_item = TransitServiceStatusSessionsItem.from_dict(sessions_item_data)



            sessions.append(sessions_item)


        transit_service_status = cls(
            service_number=service_number,
            up=up,
            stale=stale,
            reported_at=reported_at,
            interface=interface,
            sessions=sessions,
        )


        transit_service_status.additional_properties = d
        return transit_service_status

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
