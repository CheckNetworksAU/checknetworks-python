from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="ComplaintAssistance")



@_attrs_define
class ComplaintAssistance:
    """ Your request for our help with an end user's complaint, and our answer. You are still handling the complaint, and
    its deadlines are still yours.

        Attributes:
            ticket (str): The request's own ticket, for `GET /tickets/{ticketRef}`. Your end user never sees it. Example:
                INC-7F3K2Q.
            complaint (None | str): The ticket of the end user's complaint it is about. Null when you named none. Example:
                INC-4H8M2P.
            network_outage (bool): Whether it is about a network outage complaint, which we acknowledge within 3 hours at
                any time of day.
            key_issues (str): What the complaint is about.
            assessed_cause (None | str): What you think caused it, and how it could be fixed.
            their_deadlines (str): The dates you must meet for your end user.
            assistance_wanted (None | str): What you would like us to do.
            received_at (datetime.datetime):
            acknowledge_due_at (datetime.datetime): When we must acknowledge it by.
            acknowledged_at (datetime.datetime | None):
            timeframe (None | str): When we expect to have an answer. Example: By 5 pm on Friday 8 January..
            timeframe_at (datetime.datetime | None):
            proposed_resolution (None | str): What we propose.
            proposed_at (datetime.datetime | None):
     """

    ticket: str
    complaint: None | str
    network_outage: bool
    key_issues: str
    assessed_cause: None | str
    their_deadlines: str
    assistance_wanted: None | str
    received_at: datetime.datetime
    acknowledge_due_at: datetime.datetime
    acknowledged_at: datetime.datetime | None
    timeframe: None | str
    timeframe_at: datetime.datetime | None
    proposed_resolution: None | str
    proposed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ticket = self.ticket

        complaint: None | str
        complaint = self.complaint

        network_outage = self.network_outage

        key_issues = self.key_issues

        assessed_cause: None | str
        assessed_cause = self.assessed_cause

        their_deadlines = self.their_deadlines

        assistance_wanted: None | str
        assistance_wanted = self.assistance_wanted

        received_at = self.received_at.isoformat()

        acknowledge_due_at = self.acknowledge_due_at.isoformat()

        acknowledged_at: None | str
        if isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = self.acknowledged_at.isoformat()
        else:
            acknowledged_at = self.acknowledged_at

        timeframe: None | str
        timeframe = self.timeframe

        timeframe_at: None | str
        if isinstance(self.timeframe_at, datetime.datetime):
            timeframe_at = self.timeframe_at.isoformat()
        else:
            timeframe_at = self.timeframe_at

        proposed_resolution: None | str
        proposed_resolution = self.proposed_resolution

        proposed_at: None | str
        if isinstance(self.proposed_at, datetime.datetime):
            proposed_at = self.proposed_at.isoformat()
        else:
            proposed_at = self.proposed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ticket": ticket,
            "complaint": complaint,
            "networkOutage": network_outage,
            "keyIssues": key_issues,
            "assessedCause": assessed_cause,
            "theirDeadlines": their_deadlines,
            "assistanceWanted": assistance_wanted,
            "receivedAt": received_at,
            "acknowledgeDueAt": acknowledge_due_at,
            "acknowledgedAt": acknowledged_at,
            "timeframe": timeframe,
            "timeframeAt": timeframe_at,
            "proposedResolution": proposed_resolution,
            "proposedAt": proposed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ticket = d.pop("ticket")

        def _parse_complaint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        complaint = _parse_complaint(d.pop("complaint"))


        network_outage = d.pop("networkOutage")

        key_issues = d.pop("keyIssues")

        def _parse_assessed_cause(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        assessed_cause = _parse_assessed_cause(d.pop("assessedCause"))


        their_deadlines = d.pop("theirDeadlines")

        def _parse_assistance_wanted(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        assistance_wanted = _parse_assistance_wanted(d.pop("assistanceWanted"))


        received_at = datetime.datetime.fromisoformat(d.pop("receivedAt"))




        acknowledge_due_at = datetime.datetime.fromisoformat(d.pop("acknowledgeDueAt"))




        def _parse_acknowledged_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acknowledged_at_type_0 = datetime.datetime.fromisoformat(data)



                return acknowledged_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        acknowledged_at = _parse_acknowledged_at(d.pop("acknowledgedAt"))


        def _parse_timeframe(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        timeframe = _parse_timeframe(d.pop("timeframe"))


        def _parse_timeframe_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timeframe_at_type_0 = datetime.datetime.fromisoformat(data)



                return timeframe_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        timeframe_at = _parse_timeframe_at(d.pop("timeframeAt"))


        def _parse_proposed_resolution(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        proposed_resolution = _parse_proposed_resolution(d.pop("proposedResolution"))


        def _parse_proposed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposed_at_type_0 = datetime.datetime.fromisoformat(data)



                return proposed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        proposed_at = _parse_proposed_at(d.pop("proposedAt"))


        complaint_assistance = cls(
            ticket=ticket,
            complaint=complaint,
            network_outage=network_outage,
            key_issues=key_issues,
            assessed_cause=assessed_cause,
            their_deadlines=their_deadlines,
            assistance_wanted=assistance_wanted,
            received_at=received_at,
            acknowledge_due_at=acknowledge_due_at,
            acknowledged_at=acknowledged_at,
            timeframe=timeframe,
            timeframe_at=timeframe_at,
            proposed_resolution=proposed_resolution,
            proposed_at=proposed_at,
        )


        complaint_assistance.additional_properties = d
        return complaint_assistance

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
