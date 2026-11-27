from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_complaint_type_0_outcome_type_1 import check_ticket_complaint_type_0_outcome_type_1
from ..models.ticket_complaint_type_0_outcome_type_1 import TicketComplaintType0OutcomeType1
from ..models.ticket_complaint_type_0_outcome_type_2_type_1 import check_ticket_complaint_type_0_outcome_type_2_type_1
from ..models.ticket_complaint_type_0_outcome_type_2_type_1 import TicketComplaintType0OutcomeType2Type1
from ..models.ticket_complaint_type_0_outcome_type_3_type_1 import check_ticket_complaint_type_0_outcome_type_3_type_1
from ..models.ticket_complaint_type_0_outcome_type_3_type_1 import TicketComplaintType0OutcomeType3Type1
from typing import cast
import datetime






T = TypeVar("T", bound="TicketComplaintType0")



@_attrs_define
class TicketComplaintType0:
    """ The complaint and its clocks, null when the ticket is not a complaint. A complaint about one of your end users is
    yours to handle under the Telecommunications Consumer Complaints Handling Standard: acknowledge it by
    `acknowledgeDueAt`, answer an urgent one by `urgentResponseDueAt`, resolve it by `resolutionDueAt`, and answer a TIO
    case by `tioDueAt`. The due times count in working days from when the complaint was received.

        Attributes:
            urgent (bool): An urgent complaint has a shorter resolution deadline.
            received_at (datetime.datetime | None): When the complaint arrived, which the deadlines count from.
            acknowledged_at (datetime.datetime | None): When the complaint was acknowledged to the consumer, or null while
                it has not been.
            acknowledge_due_at (datetime.datetime | None):
            urgent_response_due_at (datetime.datetime | None): Set when the consumer asked for urgent handling; null
                otherwise.
            resolution_due_at (datetime.datetime | None): When the complaint must be resolved. Not the support target of the
                same name on the ticket.
            outcome (None | TicketComplaintType0OutcomeType1 | TicketComplaintType0OutcomeType2Type1 |
                TicketComplaintType0OutcomeType3Type1): How the complaint ended, once recorded. Record it with the resolve on
                `PATCH /tickets/{ticketRef}`.
            tio_reference (None | str): The TIO's case reference, once a TIO case is logged. Example: TIO-2026-00123.
            tio_due_at (datetime.datetime | None): When the response to the TIO is due, once a TIO case is logged.
     """

    urgent: bool
    received_at: datetime.datetime | None
    acknowledged_at: datetime.datetime | None
    acknowledge_due_at: datetime.datetime | None
    urgent_response_due_at: datetime.datetime | None
    resolution_due_at: datetime.datetime | None
    outcome: None | TicketComplaintType0OutcomeType1 | TicketComplaintType0OutcomeType2Type1 | TicketComplaintType0OutcomeType3Type1
    tio_reference: None | str
    tio_due_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        urgent = self.urgent

        received_at: None | str
        if isinstance(self.received_at, datetime.datetime):
            received_at = self.received_at.isoformat()
        else:
            received_at = self.received_at

        acknowledged_at: None | str
        if isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = self.acknowledged_at.isoformat()
        else:
            acknowledged_at = self.acknowledged_at

        acknowledge_due_at: None | str
        if isinstance(self.acknowledge_due_at, datetime.datetime):
            acknowledge_due_at = self.acknowledge_due_at.isoformat()
        else:
            acknowledge_due_at = self.acknowledge_due_at

        urgent_response_due_at: None | str
        if isinstance(self.urgent_response_due_at, datetime.datetime):
            urgent_response_due_at = self.urgent_response_due_at.isoformat()
        else:
            urgent_response_due_at = self.urgent_response_due_at

        resolution_due_at: None | str
        if isinstance(self.resolution_due_at, datetime.datetime):
            resolution_due_at = self.resolution_due_at.isoformat()
        else:
            resolution_due_at = self.resolution_due_at

        outcome: None | str
        if isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        elif isinstance(self.outcome, str):
            outcome = self.outcome
        else:
            outcome = self.outcome

        tio_reference: None | str
        tio_reference = self.tio_reference

        tio_due_at: None | str
        if isinstance(self.tio_due_at, datetime.datetime):
            tio_due_at = self.tio_due_at.isoformat()
        else:
            tio_due_at = self.tio_due_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "urgent": urgent,
            "receivedAt": received_at,
            "acknowledgedAt": acknowledged_at,
            "acknowledgeDueAt": acknowledge_due_at,
            "urgentResponseDueAt": urgent_response_due_at,
            "resolutionDueAt": resolution_due_at,
            "outcome": outcome,
            "tioReference": tio_reference,
            "tioDueAt": tio_due_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        urgent = d.pop("urgent")

        def _parse_received_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                received_at_type_0 = datetime.datetime.fromisoformat(data)



                return received_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        received_at = _parse_received_at(d.pop("receivedAt"))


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


        def _parse_acknowledge_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acknowledge_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return acknowledge_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        acknowledge_due_at = _parse_acknowledge_due_at(d.pop("acknowledgeDueAt"))


        def _parse_urgent_response_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                urgent_response_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return urgent_response_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        urgent_response_due_at = _parse_urgent_response_due_at(d.pop("urgentResponseDueAt"))


        def _parse_resolution_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolution_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolution_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resolution_due_at = _parse_resolution_due_at(d.pop("resolutionDueAt"))


        def _parse_outcome(data: object) -> None | TicketComplaintType0OutcomeType1 | TicketComplaintType0OutcomeType2Type1 | TicketComplaintType0OutcomeType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = check_ticket_complaint_type_0_outcome_type_1(data)



                return outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = check_ticket_complaint_type_0_outcome_type_2_type_1(data)



                return outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = check_ticket_complaint_type_0_outcome_type_3_type_1(data)



                return outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0OutcomeType1 | TicketComplaintType0OutcomeType2Type1 | TicketComplaintType0OutcomeType3Type1, data)

        outcome = _parse_outcome(d.pop("outcome"))


        def _parse_tio_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tio_reference = _parse_tio_reference(d.pop("tioReference"))


        def _parse_tio_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tio_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return tio_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        tio_due_at = _parse_tio_due_at(d.pop("tioDueAt"))


        ticket_complaint_type_0 = cls(
            urgent=urgent,
            received_at=received_at,
            acknowledged_at=acknowledged_at,
            acknowledge_due_at=acknowledge_due_at,
            urgent_response_due_at=urgent_response_due_at,
            resolution_due_at=resolution_due_at,
            outcome=outcome,
            tio_reference=tio_reference,
            tio_due_at=tio_due_at,
        )


        ticket_complaint_type_0.additional_properties = d
        return ticket_complaint_type_0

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
