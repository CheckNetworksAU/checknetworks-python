from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="TeamsDirectRoutingInternationalHoldType0")



@_attrs_define
class TeamsDirectRoutingInternationalHoldType0:
    """ An international-cap hold on the service, or null. While it is in force we refuse the service's international calls.
    Calls within Australia, and 000, still go. Raise a support ticket to have it released.

        Attributes:
            since (datetime.datetime | None): When the hold was placed.
            cap_minutes (int): The service's international minutes cap for the period.
            tripped_minutes (int): The international minutes the service had made when the hold was placed.
     """

    since: datetime.datetime | None
    cap_minutes: int
    tripped_minutes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        since: None | str
        if isinstance(self.since, datetime.datetime):
            since = self.since.isoformat()
        else:
            since = self.since

        cap_minutes = self.cap_minutes

        tripped_minutes = self.tripped_minutes


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "since": since,
            "capMinutes": cap_minutes,
            "trippedMinutes": tripped_minutes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_since(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                since_type_0 = datetime.datetime.fromisoformat(data)



                return since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        since = _parse_since(d.pop("since"))


        cap_minutes = d.pop("capMinutes")

        tripped_minutes = d.pop("trippedMinutes")

        teams_direct_routing_international_hold_type_0 = cls(
            since=since,
            cap_minutes=cap_minutes,
            tripped_minutes=tripped_minutes,
        )


        teams_direct_routing_international_hold_type_0.additional_properties = d
        return teams_direct_routing_international_hold_type_0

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
