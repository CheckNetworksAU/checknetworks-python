from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.complaint_cause_type_1 import check_complaint_cause_type_1
from ..models.complaint_cause_type_1 import ComplaintCauseType1
from ..models.complaint_cause_type_2_type_1 import check_complaint_cause_type_2_type_1
from ..models.complaint_cause_type_2_type_1 import ComplaintCauseType2Type1
from ..models.complaint_cause_type_3_type_1 import check_complaint_cause_type_3_type_1
from ..models.complaint_cause_type_3_type_1 import ComplaintCauseType3Type1
from ..models.network_outage_complaint_urgent_reason_type_1 import check_network_outage_complaint_urgent_reason_type_1
from ..models.network_outage_complaint_urgent_reason_type_1 import NetworkOutageComplaintUrgentReasonType1
from ..models.network_outage_complaint_urgent_reason_type_2_type_1 import check_network_outage_complaint_urgent_reason_type_2_type_1
from ..models.network_outage_complaint_urgent_reason_type_2_type_1 import NetworkOutageComplaintUrgentReasonType2Type1
from ..models.network_outage_complaint_urgent_reason_type_3_type_1 import check_network_outage_complaint_urgent_reason_type_3_type_1
from ..models.network_outage_complaint_urgent_reason_type_3_type_1 import NetworkOutageComplaintUrgentReasonType3Type1
from ..models.ticket_outage_complaint_type_0_determination_type_1 import check_ticket_outage_complaint_type_0_determination_type_1
from ..models.ticket_outage_complaint_type_0_determination_type_1 import TicketOutageComplaintType0DeterminationType1
from ..models.ticket_outage_complaint_type_0_determination_type_2_type_1 import check_ticket_outage_complaint_type_0_determination_type_2_type_1
from ..models.ticket_outage_complaint_type_0_determination_type_2_type_1 import TicketOutageComplaintType0DeterminationType2Type1
from ..models.ticket_outage_complaint_type_0_determination_type_3_type_1 import check_ticket_outage_complaint_type_0_determination_type_3_type_1
from ..models.ticket_outage_complaint_type_0_determination_type_3_type_1 import TicketOutageComplaintType0DeterminationType3Type1
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="TicketOutageComplaintType0")



@_attrs_define
class TicketOutageComplaintType0:
    """ Your end user's report that their service isn't working, and the network outage complaint it became. Null on a
    ticket that reports no such thing, and on your own tickets to us.

        Attributes:
            reported_at (datetime.datetime | Unset): When they reported it.
            determination (None | TicketOutageComplaintType0DeterminationType1 |
                TicketOutageComplaintType0DeterminationType2Type1 | TicketOutageComplaintType0DeterminationType3Type1 | Unset):
                What you decided it is. Null until you decide.
            determined_at (datetime.datetime | None | Unset):
            urgent (bool | Unset):
            urgent_reason (NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 |
                NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset): Why a network outage complaint is urgent:
                `safety_or_health_risk` when the outage puts someone's safety or health at serious risk, or
                `priority_assistance` when the service has Priority Assistance. Null when it is not urgent.
            outage (None | str | Unset): The reference of the outage it is about, as `GET /outages` gives it. Example:
                OUT-7K3F9Q.
            acknowledged_at (datetime.datetime | None | Unset):
            restored_at (datetime.datetime | None | Unset): When their service was recorded as working again.
            notice_given_at (datetime.datetime | None | Unset): When they were given the written notice that the service is
                back.
            confirmation_due_at (datetime.datetime | None | Unset): Only on an urgent complaint: ask them whether their
                service works by this time, 2 calendar days after the written notice.
            confirmed_at (datetime.datetime | None | Unset): When they last told you whether it works.
            working (bool | None | Unset): Whether they said their service works. Null until they answer.
            further_steps_due_at (datetime.datetime | None | Unset): Only on an urgent complaint they say isn't fixed: take
                further steps by this time, 2 working days after their answer.
            can_close_from (datetime.datetime | None | Unset): 3 working days after the written notice. The complaint can
                close sooner if they tell you their service works.
            close_blocked_reason (None | str | Unset): Why it can't close yet. Null when it can, or when it is closed.
            closed_at (datetime.datetime | None | Unset):
            representative_name (None | str | Unset): The person speaking for your end user.
            representative_contact (None | str | Unset):
            investigation (None | str | Unset):
            agreed_actions (None | str | Unset):
            cause (ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset): What caused
                the complaint, for the quarterly analysis you must do. `billing`: a wrong charge, credit or payment. `fault`: a
                service fault or outage. `connection`: a late or failed connection, change or number transfer. `contract`: what
                was promised or explained, or a cancellation. `customer_service`: how they were treated. `credit`: a credit
                check, debt collection, hardship or disconnection. `privacy`: their personal information, or a scam. Null until
                you choose one. Example: fault.
            tio_reference (None | str | Unset):
            tio_due_at (datetime.datetime | None | Unset):
     """

    reported_at: datetime.datetime | Unset = UNSET
    determination: None | TicketOutageComplaintType0DeterminationType1 | TicketOutageComplaintType0DeterminationType2Type1 | TicketOutageComplaintType0DeterminationType3Type1 | Unset = UNSET
    determined_at: datetime.datetime | None | Unset = UNSET
    urgent: bool | Unset = UNSET
    urgent_reason: NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 | NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset = UNSET
    outage: None | str | Unset = UNSET
    acknowledged_at: datetime.datetime | None | Unset = UNSET
    restored_at: datetime.datetime | None | Unset = UNSET
    notice_given_at: datetime.datetime | None | Unset = UNSET
    confirmation_due_at: datetime.datetime | None | Unset = UNSET
    confirmed_at: datetime.datetime | None | Unset = UNSET
    working: bool | None | Unset = UNSET
    further_steps_due_at: datetime.datetime | None | Unset = UNSET
    can_close_from: datetime.datetime | None | Unset = UNSET
    close_blocked_reason: None | str | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    representative_name: None | str | Unset = UNSET
    representative_contact: None | str | Unset = UNSET
    investigation: None | str | Unset = UNSET
    agreed_actions: None | str | Unset = UNSET
    cause: ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset = UNSET
    tio_reference: None | str | Unset = UNSET
    tio_due_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reported_at: str | Unset = UNSET
        if not isinstance(self.reported_at, Unset):
            reported_at = self.reported_at.isoformat()

        determination: None | str | Unset
        if isinstance(self.determination, Unset):
            determination = UNSET
        elif isinstance(self.determination, str):
            determination = self.determination
        elif isinstance(self.determination, str):
            determination = self.determination
        elif isinstance(self.determination, str):
            determination = self.determination
        else:
            determination = self.determination

        determined_at: None | str | Unset
        if isinstance(self.determined_at, Unset):
            determined_at = UNSET
        elif isinstance(self.determined_at, datetime.datetime):
            determined_at = self.determined_at.isoformat()
        else:
            determined_at = self.determined_at

        urgent = self.urgent

        urgent_reason: None | str | Unset
        if isinstance(self.urgent_reason, Unset):
            urgent_reason = UNSET
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        else:
            urgent_reason = self.urgent_reason

        outage: None | str | Unset
        if isinstance(self.outage, Unset):
            outage = UNSET
        else:
            outage = self.outage

        acknowledged_at: None | str | Unset
        if isinstance(self.acknowledged_at, Unset):
            acknowledged_at = UNSET
        elif isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = self.acknowledged_at.isoformat()
        else:
            acknowledged_at = self.acknowledged_at

        restored_at: None | str | Unset
        if isinstance(self.restored_at, Unset):
            restored_at = UNSET
        elif isinstance(self.restored_at, datetime.datetime):
            restored_at = self.restored_at.isoformat()
        else:
            restored_at = self.restored_at

        notice_given_at: None | str | Unset
        if isinstance(self.notice_given_at, Unset):
            notice_given_at = UNSET
        elif isinstance(self.notice_given_at, datetime.datetime):
            notice_given_at = self.notice_given_at.isoformat()
        else:
            notice_given_at = self.notice_given_at

        confirmation_due_at: None | str | Unset
        if isinstance(self.confirmation_due_at, Unset):
            confirmation_due_at = UNSET
        elif isinstance(self.confirmation_due_at, datetime.datetime):
            confirmation_due_at = self.confirmation_due_at.isoformat()
        else:
            confirmation_due_at = self.confirmation_due_at

        confirmed_at: None | str | Unset
        if isinstance(self.confirmed_at, Unset):
            confirmed_at = UNSET
        elif isinstance(self.confirmed_at, datetime.datetime):
            confirmed_at = self.confirmed_at.isoformat()
        else:
            confirmed_at = self.confirmed_at

        working: bool | None | Unset
        if isinstance(self.working, Unset):
            working = UNSET
        else:
            working = self.working

        further_steps_due_at: None | str | Unset
        if isinstance(self.further_steps_due_at, Unset):
            further_steps_due_at = UNSET
        elif isinstance(self.further_steps_due_at, datetime.datetime):
            further_steps_due_at = self.further_steps_due_at.isoformat()
        else:
            further_steps_due_at = self.further_steps_due_at

        can_close_from: None | str | Unset
        if isinstance(self.can_close_from, Unset):
            can_close_from = UNSET
        elif isinstance(self.can_close_from, datetime.datetime):
            can_close_from = self.can_close_from.isoformat()
        else:
            can_close_from = self.can_close_from

        close_blocked_reason: None | str | Unset
        if isinstance(self.close_blocked_reason, Unset):
            close_blocked_reason = UNSET
        else:
            close_blocked_reason = self.close_blocked_reason

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        representative_name: None | str | Unset
        if isinstance(self.representative_name, Unset):
            representative_name = UNSET
        else:
            representative_name = self.representative_name

        representative_contact: None | str | Unset
        if isinstance(self.representative_contact, Unset):
            representative_contact = UNSET
        else:
            representative_contact = self.representative_contact

        investigation: None | str | Unset
        if isinstance(self.investigation, Unset):
            investigation = UNSET
        else:
            investigation = self.investigation

        agreed_actions: None | str | Unset
        if isinstance(self.agreed_actions, Unset):
            agreed_actions = UNSET
        else:
            agreed_actions = self.agreed_actions

        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        else:
            cause = self.cause

        tio_reference: None | str | Unset
        if isinstance(self.tio_reference, Unset):
            tio_reference = UNSET
        else:
            tio_reference = self.tio_reference

        tio_due_at: None | str | Unset
        if isinstance(self.tio_due_at, Unset):
            tio_due_at = UNSET
        elif isinstance(self.tio_due_at, datetime.datetime):
            tio_due_at = self.tio_due_at.isoformat()
        else:
            tio_due_at = self.tio_due_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reported_at is not UNSET:
            field_dict["reportedAt"] = reported_at
        if determination is not UNSET:
            field_dict["determination"] = determination
        if determined_at is not UNSET:
            field_dict["determinedAt"] = determined_at
        if urgent is not UNSET:
            field_dict["urgent"] = urgent
        if urgent_reason is not UNSET:
            field_dict["urgentReason"] = urgent_reason
        if outage is not UNSET:
            field_dict["outage"] = outage
        if acknowledged_at is not UNSET:
            field_dict["acknowledgedAt"] = acknowledged_at
        if restored_at is not UNSET:
            field_dict["restoredAt"] = restored_at
        if notice_given_at is not UNSET:
            field_dict["noticeGivenAt"] = notice_given_at
        if confirmation_due_at is not UNSET:
            field_dict["confirmationDueAt"] = confirmation_due_at
        if confirmed_at is not UNSET:
            field_dict["confirmedAt"] = confirmed_at
        if working is not UNSET:
            field_dict["working"] = working
        if further_steps_due_at is not UNSET:
            field_dict["furtherStepsDueAt"] = further_steps_due_at
        if can_close_from is not UNSET:
            field_dict["canCloseFrom"] = can_close_from
        if close_blocked_reason is not UNSET:
            field_dict["closeBlockedReason"] = close_blocked_reason
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if representative_name is not UNSET:
            field_dict["representativeName"] = representative_name
        if representative_contact is not UNSET:
            field_dict["representativeContact"] = representative_contact
        if investigation is not UNSET:
            field_dict["investigation"] = investigation
        if agreed_actions is not UNSET:
            field_dict["agreedActions"] = agreed_actions
        if cause is not UNSET:
            field_dict["cause"] = cause
        if tio_reference is not UNSET:
            field_dict["tioReference"] = tio_reference
        if tio_due_at is not UNSET:
            field_dict["tioDueAt"] = tio_due_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _reported_at = d.pop("reportedAt", UNSET)
        reported_at: datetime.datetime | Unset
        if isinstance(_reported_at,  Unset):
            reported_at = UNSET
        else:
            reported_at = datetime.datetime.fromisoformat(_reported_at)




        def _parse_determination(data: object) -> None | TicketOutageComplaintType0DeterminationType1 | TicketOutageComplaintType0DeterminationType2Type1 | TicketOutageComplaintType0DeterminationType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                determination_type_1 = check_ticket_outage_complaint_type_0_determination_type_1(data)



                return determination_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                determination_type_2_type_1 = check_ticket_outage_complaint_type_0_determination_type_2_type_1(data)



                return determination_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                determination_type_3_type_1 = check_ticket_outage_complaint_type_0_determination_type_3_type_1(data)



                return determination_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketOutageComplaintType0DeterminationType1 | TicketOutageComplaintType0DeterminationType2Type1 | TicketOutageComplaintType0DeterminationType3Type1 | Unset, data)

        determination = _parse_determination(d.pop("determination", UNSET))


        def _parse_determined_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                determined_at_type_0 = datetime.datetime.fromisoformat(data)



                return determined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        determined_at = _parse_determined_at(d.pop("determinedAt", UNSET))


        urgent = d.pop("urgent", UNSET)

        def _parse_urgent_reason(data: object) -> NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 | NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_network_outage_complaint_urgent_reason_type_1 = check_network_outage_complaint_urgent_reason_type_1(data)



                return componentsschemas_network_outage_complaint_urgent_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_network_outage_complaint_urgent_reason_type_2_type_1 = check_network_outage_complaint_urgent_reason_type_2_type_1(data)



                return componentsschemas_network_outage_complaint_urgent_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_network_outage_complaint_urgent_reason_type_3_type_1 = check_network_outage_complaint_urgent_reason_type_3_type_1(data)



                return componentsschemas_network_outage_complaint_urgent_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NetworkOutageComplaintUrgentReasonType1 | NetworkOutageComplaintUrgentReasonType2Type1 | NetworkOutageComplaintUrgentReasonType3Type1 | None | Unset, data)

        urgent_reason = _parse_urgent_reason(d.pop("urgentReason", UNSET))


        def _parse_outage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outage = _parse_outage(d.pop("outage", UNSET))


        def _parse_acknowledged_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acknowledged_at_type_0 = datetime.datetime.fromisoformat(data)



                return acknowledged_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        acknowledged_at = _parse_acknowledged_at(d.pop("acknowledgedAt", UNSET))


        def _parse_restored_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                restored_at_type_0 = datetime.datetime.fromisoformat(data)



                return restored_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        restored_at = _parse_restored_at(d.pop("restoredAt", UNSET))


        def _parse_notice_given_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                notice_given_at_type_0 = datetime.datetime.fromisoformat(data)



                return notice_given_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        notice_given_at = _parse_notice_given_at(d.pop("noticeGivenAt", UNSET))


        def _parse_confirmation_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmation_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return confirmation_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        confirmation_due_at = _parse_confirmation_due_at(d.pop("confirmationDueAt", UNSET))


        def _parse_confirmed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                confirmed_at_type_0 = datetime.datetime.fromisoformat(data)



                return confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        confirmed_at = _parse_confirmed_at(d.pop("confirmedAt", UNSET))


        def _parse_working(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        working = _parse_working(d.pop("working", UNSET))


        def _parse_further_steps_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                further_steps_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return further_steps_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        further_steps_due_at = _parse_further_steps_due_at(d.pop("furtherStepsDueAt", UNSET))


        def _parse_can_close_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                can_close_from_type_0 = datetime.datetime.fromisoformat(data)



                return can_close_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        can_close_from = _parse_can_close_from(d.pop("canCloseFrom", UNSET))


        def _parse_close_blocked_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        close_blocked_reason = _parse_close_blocked_reason(d.pop("closeBlockedReason", UNSET))


        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        def _parse_representative_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        representative_name = _parse_representative_name(d.pop("representativeName", UNSET))


        def _parse_representative_contact(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        representative_contact = _parse_representative_contact(d.pop("representativeContact", UNSET))


        def _parse_investigation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        investigation = _parse_investigation(d.pop("investigation", UNSET))


        def _parse_agreed_actions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agreed_actions = _parse_agreed_actions(d.pop("agreedActions", UNSET))


        def _parse_cause(data: object) -> ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_1 = check_complaint_cause_type_1(data)



                return componentsschemas_complaint_cause_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_2_type_1 = check_complaint_cause_type_2_type_1(data)



                return componentsschemas_complaint_cause_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_cause_type_3_type_1 = check_complaint_cause_type_3_type_1(data)



                return componentsschemas_complaint_cause_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))


        def _parse_tio_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tio_reference = _parse_tio_reference(d.pop("tioReference", UNSET))


        def _parse_tio_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tio_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return tio_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        tio_due_at = _parse_tio_due_at(d.pop("tioDueAt", UNSET))


        ticket_outage_complaint_type_0 = cls(
            reported_at=reported_at,
            determination=determination,
            determined_at=determined_at,
            urgent=urgent,
            urgent_reason=urgent_reason,
            outage=outage,
            acknowledged_at=acknowledged_at,
            restored_at=restored_at,
            notice_given_at=notice_given_at,
            confirmation_due_at=confirmation_due_at,
            confirmed_at=confirmed_at,
            working=working,
            further_steps_due_at=further_steps_due_at,
            can_close_from=can_close_from,
            close_blocked_reason=close_blocked_reason,
            closed_at=closed_at,
            representative_name=representative_name,
            representative_contact=representative_contact,
            investigation=investigation,
            agreed_actions=agreed_actions,
            cause=cause,
            tio_reference=tio_reference,
            tio_due_at=tio_due_at,
        )


        ticket_outage_complaint_type_0.additional_properties = d
        return ticket_outage_complaint_type_0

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
