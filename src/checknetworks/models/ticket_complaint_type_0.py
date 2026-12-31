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
from ..models.complaint_urgent_reason_type_1 import check_complaint_urgent_reason_type_1
from ..models.complaint_urgent_reason_type_1 import ComplaintUrgentReasonType1
from ..models.complaint_urgent_reason_type_2_type_1 import check_complaint_urgent_reason_type_2_type_1
from ..models.complaint_urgent_reason_type_2_type_1 import ComplaintUrgentReasonType2Type1
from ..models.complaint_urgent_reason_type_3_type_1 import check_complaint_urgent_reason_type_3_type_1
from ..models.complaint_urgent_reason_type_3_type_1 import ComplaintUrgentReasonType3Type1
from ..models.ticket_complaint_type_0_assessment_type_1 import check_ticket_complaint_type_0_assessment_type_1
from ..models.ticket_complaint_type_0_assessment_type_1 import TicketComplaintType0AssessmentType1
from ..models.ticket_complaint_type_0_assessment_type_2_type_1 import check_ticket_complaint_type_0_assessment_type_2_type_1
from ..models.ticket_complaint_type_0_assessment_type_2_type_1 import TicketComplaintType0AssessmentType2Type1
from ..models.ticket_complaint_type_0_assessment_type_3_type_1 import check_ticket_complaint_type_0_assessment_type_3_type_1
from ..models.ticket_complaint_type_0_assessment_type_3_type_1 import TicketComplaintType0AssessmentType3Type1
from ..models.ticket_complaint_type_0_channel_type_1 import check_ticket_complaint_type_0_channel_type_1
from ..models.ticket_complaint_type_0_channel_type_1 import TicketComplaintType0ChannelType1
from ..models.ticket_complaint_type_0_channel_type_2_type_1 import check_ticket_complaint_type_0_channel_type_2_type_1
from ..models.ticket_complaint_type_0_channel_type_2_type_1 import TicketComplaintType0ChannelType2Type1
from ..models.ticket_complaint_type_0_channel_type_3_type_1 import check_ticket_complaint_type_0_channel_type_3_type_1
from ..models.ticket_complaint_type_0_channel_type_3_type_1 import TicketComplaintType0ChannelType3Type1
from ..models.ticket_complaint_type_0_close_basis_type_1 import check_ticket_complaint_type_0_close_basis_type_1
from ..models.ticket_complaint_type_0_close_basis_type_1 import TicketComplaintType0CloseBasisType1
from ..models.ticket_complaint_type_0_close_basis_type_2_type_1 import check_ticket_complaint_type_0_close_basis_type_2_type_1
from ..models.ticket_complaint_type_0_close_basis_type_2_type_1 import TicketComplaintType0CloseBasisType2Type1
from ..models.ticket_complaint_type_0_close_basis_type_3_type_1 import check_ticket_complaint_type_0_close_basis_type_3_type_1
from ..models.ticket_complaint_type_0_close_basis_type_3_type_1 import TicketComplaintType0CloseBasisType3Type1
from ..models.ticket_complaint_type_0_consent_method_type_1 import check_ticket_complaint_type_0_consent_method_type_1
from ..models.ticket_complaint_type_0_consent_method_type_1 import TicketComplaintType0ConsentMethodType1
from ..models.ticket_complaint_type_0_consent_method_type_2_type_1 import check_ticket_complaint_type_0_consent_method_type_2_type_1
from ..models.ticket_complaint_type_0_consent_method_type_2_type_1 import TicketComplaintType0ConsentMethodType2Type1
from ..models.ticket_complaint_type_0_consent_method_type_3_type_1 import check_ticket_complaint_type_0_consent_method_type_3_type_1
from ..models.ticket_complaint_type_0_consent_method_type_3_type_1 import TicketComplaintType0ConsentMethodType3Type1
from ..models.ticket_complaint_type_0_outcome_type_1 import check_ticket_complaint_type_0_outcome_type_1
from ..models.ticket_complaint_type_0_outcome_type_1 import TicketComplaintType0OutcomeType1
from ..models.ticket_complaint_type_0_outcome_type_2_type_1 import check_ticket_complaint_type_0_outcome_type_2_type_1
from ..models.ticket_complaint_type_0_outcome_type_2_type_1 import TicketComplaintType0OutcomeType2Type1
from ..models.ticket_complaint_type_0_outcome_type_3_type_1 import check_ticket_complaint_type_0_outcome_type_3_type_1
from ..models.ticket_complaint_type_0_outcome_type_3_type_1 import TicketComplaintType0OutcomeType3Type1
from ..models.ticket_complaint_type_0_proposal_method_type_1 import check_ticket_complaint_type_0_proposal_method_type_1
from ..models.ticket_complaint_type_0_proposal_method_type_1 import TicketComplaintType0ProposalMethodType1
from ..models.ticket_complaint_type_0_proposal_method_type_2_type_1 import check_ticket_complaint_type_0_proposal_method_type_2_type_1
from ..models.ticket_complaint_type_0_proposal_method_type_2_type_1 import TicketComplaintType0ProposalMethodType2Type1
from ..models.ticket_complaint_type_0_proposal_method_type_3_type_1 import check_ticket_complaint_type_0_proposal_method_type_3_type_1
from ..models.ticket_complaint_type_0_proposal_method_type_3_type_1 import TicketComplaintType0ProposalMethodType3Type1
from ..models.ticket_complaint_type_0_response_type_1 import check_ticket_complaint_type_0_response_type_1
from ..models.ticket_complaint_type_0_response_type_1 import TicketComplaintType0ResponseType1
from ..models.ticket_complaint_type_0_response_type_2_type_1 import check_ticket_complaint_type_0_response_type_2_type_1
from ..models.ticket_complaint_type_0_response_type_2_type_1 import TicketComplaintType0ResponseType2Type1
from ..models.ticket_complaint_type_0_response_type_3_type_1 import check_ticket_complaint_type_0_response_type_3_type_1
from ..models.ticket_complaint_type_0_response_type_3_type_1 import TicketComplaintType0ResponseType3Type1
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.complaint_contact_attempt import ComplaintContactAttempt





T = TypeVar("T", bound="TicketComplaintType0")



@_attrs_define
class TicketComplaintType0:
    """ The complaint and its clocks. Null when the ticket is not a complaint. A complaint about one of your end users is
    yours to handle under the Telecommunications Consumer Complaints Handling Standard. Acknowledge it by
    `acknowledgeDueAt`. When they ask for priority or escalation, advise them by `urgentResponseDueAt` and assess it by
    `assessmentDueAt`. Propose a resolution by `resolutionDueAt`, and fix a billing error by `billingErrorDueAt`. Answer
    a TIO case by `tioDueAt`. The acknowledgement and resolution times count in working days from when the complaint was
    received.

        Attributes:
            urgent (bool): An urgent complaint has a shorter resolution deadline.
            urgent_reason (ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 |
                None): Why the complaint is urgent. `hardship_disconnection`: the consumer is in financial hardship and may be
                disconnected. `disconnection_no_due_process`: they were disconnected, or will be, without due process.
                `priority_assistance`: they receive Priority Assistance for the service. `safety_threat`: there is a threat to
                someone's safety, such as family violence. Only the login that raised a safety complaint sees it in your end
                user's portal, and your partners never see it. Example: hardship_disconnection.
            channel (None | TicketComplaintType0ChannelType1 | TicketComplaintType0ChannelType2Type1 |
                TicketComplaintType0ChannelType3Type1): How the complaint came in.
            received_at (datetime.datetime | None): When the complaint arrived, which the deadlines count from.
            acknowledged_at (datetime.datetime | None): When the complaint was acknowledged to the consumer. Null while it
                has not been.
            acknowledge_due_at (datetime.datetime | None):
            urgent_response_due_at (datetime.datetime | None): When a consumer who asked for priority or escalation must be
                told how it works, 24 hours after they asked. Null when they have not asked.
            resolution_due_at (datetime.datetime | None): When a resolution must be proposed to the consumer. On an urgent
                complaint, when it must also be in place. A billing error does not change it. Not the support target of the same
                name on the ticket.
            proposed_resolution (None | str): What the consumer was offered to settle the complaint, once recorded.
            proposed_at (datetime.datetime | None): When a resolution was first proposed. Meets `resolutionDueAt` unless the
                complaint is urgent.
            billing_error (bool): The complaint is about a billing error, so it also has a `billingErrorDueAt`.
            billing_period_end (datetime.date | None): The end of the end user's next bill period, as you gave it. Null
                where we bill them, or you have not said. Example: 2027-02-28.
            billing_error_due_at (datetime.datetime | None): When a billing error must be fixed. The end of the next bill
                period or 30 calendar days from receipt, whichever comes first. Null when it is not a billing error.
            disputed_invoice (None | str): The number of the end user's invoice they dispute, if any. Example: INV-000123.
            disputed_amount (None | str): How much of that invoice they dispute. Example: 49.95.
            accepted_at (datetime.datetime | None): When the consumer accepted the proposed resolution.
            carry_out_due_at (datetime.datetime | None): When an accepted resolution must be in place.
            carried_out_at (datetime.datetime | None): When everything agreed was finished.
            proposal_method (None | TicketComplaintType0ProposalMethodType1 | TicketComplaintType0ProposalMethodType2Type1 |
                TicketComplaintType0ProposalMethodType3Type1): How the consumer was told about it. Null on a resolution recorded
                before this was asked for.
            proposal_reasons (None | str): Why that resolution was proposed.
            respond_by (datetime.date | None): The day the consumer was asked to answer by. Example: 2027-01-15.
            response (None | TicketComplaintType0ResponseType1 | TicketComplaintType0ResponseType2Type1 |
                TicketComplaintType0ResponseType3Type1): The consumer's answer to the proposed resolution. Null while there is
                none, or after a different one is proposed.
            response_at (datetime.datetime | None):
            response_reason (None | str): The reason they gave.
            in_writing_requested_at (datetime.datetime | None): When they asked for the resolution in writing, which you owe
                them within 5 working days.
            representative_name (None | str): The person speaking for the consumer, if someone is.
            representative_contact (None | str): That person's phone number or email address.
            investigation (None | str): What was found when the complaint was looked into.
            agreed_actions (None | str): What was agreed with the consumer.
            cause (ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None): What caused the
                complaint, for the quarterly analysis you must do. `billing`: a wrong charge, credit or payment. `fault`: a
                service fault or outage. `connection`: a late or failed connection, change or number transfer. `contract`: what
                was promised or explained, or a cancellation. `customer_service`: how they were treated. `credit`: a credit
                check, debt collection, hardship or disconnection. `privacy`: their personal information, or a scam. Null until
                you choose one. Example: fault.
            contact_attempts (list[ComplaintContactAttempt]): Attempts to reach the consumer, oldest first.
            invited_at (datetime.datetime | None): When a consumer who could not be reached was written to and invited to
                make contact.
            invited_until (datetime.date | None): The last day that invitation gave them. Example: 2027-01-15.
            escalation_requested_at (datetime.datetime | None): When the consumer asked for priority or escalation, or said
                they were unhappy with the progress.
            escalation_advised_at (datetime.datetime | None): When they were told how complaints are prioritised and
                escalated. Meets `urgentResponseDueAt`.
            assessment_due_at (datetime.datetime | None): When their request must be assessed, 5 working days after they
                asked.
            assessed_at (datetime.datetime | None): When their request was assessed. Meets `assessmentDueAt`.
            assessment (None | TicketComplaintType0AssessmentType1 | TicketComplaintType0AssessmentType2Type1 |
                TicketComplaintType0AssessmentType3Type1): What the assessment decided.
            assessment_reason (None | str): Why that was decided.
            delay_cause (None | str): Why the complaint is taking longer than its deadline, once a delay is logged.
            delayed_until (datetime.datetime | None): The new date the consumer was given. The original deadlines do not
                move.
            delay_notified_at (datetime.datetime | None): When the consumer was told of the delay.
            delay_advice_wanted (bool): A resolution deadline is close or past and the consumer has not been told of a
                delay. If you will not meet it, log the delay before it passes.
            ombudsman_information_due_at (datetime.datetime | None): Set once the complaint has been open for 30 calendar
                days without the consumer being given the TIO's details. They are due the next working day.
            ombudsman_information_sent_at (datetime.datetime | None): When the consumer was first given the TIO's details in
                a notice. Meets `ombudsmanInformationDueAt`.
            close_basis (None | TicketComplaintType0CloseBasisType1 | TicketComplaintType0CloseBasisType2Type1 |
                TicketComplaintType0CloseBasisType3Type1): What let an end user's complaint close. `consent`: they agreed.
                `no_further_action`: nothing more could be done, or it was frivolous or vexatious. `unable_to_contact`: they
                could not be reached. Null while it is open, and on your own complaint about us.
            consent_at (datetime.datetime | None): When the consumer agreed to the complaint closing.
            consent_method (None | TicketComplaintType0ConsentMethodType1 | TicketComplaintType0ConsentMethodType2Type1 |
                TicketComplaintType0ConsentMethodType3Type1): How they agreed. Null where accepting the proposed resolution was
                their agreement.
            outcome (None | TicketComplaintType0OutcomeType1 | TicketComplaintType0OutcomeType2Type1 |
                TicketComplaintType0OutcomeType3Type1): How the complaint ended, once recorded. Record an end user's with `POST
                /tickets/{ticketRef}/complaint/outcome`, and your own with the resolve on `PATCH /tickets/{ticketRef}`.
            tio_reference (None | str): The TIO's case reference, once a TIO case is logged. Example: TIO-2026-00123.
            tio_due_at (datetime.datetime | None): When the response to the TIO is due, once a TIO case is logged.
     """

    urgent: bool
    urgent_reason: ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 | None
    channel: None | TicketComplaintType0ChannelType1 | TicketComplaintType0ChannelType2Type1 | TicketComplaintType0ChannelType3Type1
    received_at: datetime.datetime | None
    acknowledged_at: datetime.datetime | None
    acknowledge_due_at: datetime.datetime | None
    urgent_response_due_at: datetime.datetime | None
    resolution_due_at: datetime.datetime | None
    proposed_resolution: None | str
    proposed_at: datetime.datetime | None
    billing_error: bool
    billing_period_end: datetime.date | None
    billing_error_due_at: datetime.datetime | None
    disputed_invoice: None | str
    disputed_amount: None | str
    accepted_at: datetime.datetime | None
    carry_out_due_at: datetime.datetime | None
    carried_out_at: datetime.datetime | None
    proposal_method: None | TicketComplaintType0ProposalMethodType1 | TicketComplaintType0ProposalMethodType2Type1 | TicketComplaintType0ProposalMethodType3Type1
    proposal_reasons: None | str
    respond_by: datetime.date | None
    response: None | TicketComplaintType0ResponseType1 | TicketComplaintType0ResponseType2Type1 | TicketComplaintType0ResponseType3Type1
    response_at: datetime.datetime | None
    response_reason: None | str
    in_writing_requested_at: datetime.datetime | None
    representative_name: None | str
    representative_contact: None | str
    investigation: None | str
    agreed_actions: None | str
    cause: ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None
    contact_attempts: list[ComplaintContactAttempt]
    invited_at: datetime.datetime | None
    invited_until: datetime.date | None
    escalation_requested_at: datetime.datetime | None
    escalation_advised_at: datetime.datetime | None
    assessment_due_at: datetime.datetime | None
    assessed_at: datetime.datetime | None
    assessment: None | TicketComplaintType0AssessmentType1 | TicketComplaintType0AssessmentType2Type1 | TicketComplaintType0AssessmentType3Type1
    assessment_reason: None | str
    delay_cause: None | str
    delayed_until: datetime.datetime | None
    delay_notified_at: datetime.datetime | None
    delay_advice_wanted: bool
    ombudsman_information_due_at: datetime.datetime | None
    ombudsman_information_sent_at: datetime.datetime | None
    close_basis: None | TicketComplaintType0CloseBasisType1 | TicketComplaintType0CloseBasisType2Type1 | TicketComplaintType0CloseBasisType3Type1
    consent_at: datetime.datetime | None
    consent_method: None | TicketComplaintType0ConsentMethodType1 | TicketComplaintType0ConsentMethodType2Type1 | TicketComplaintType0ConsentMethodType3Type1
    outcome: None | TicketComplaintType0OutcomeType1 | TicketComplaintType0OutcomeType2Type1 | TicketComplaintType0OutcomeType3Type1
    tio_reference: None | str
    tio_due_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.complaint_contact_attempt import ComplaintContactAttempt # noqa: PLC0415
        urgent = self.urgent

        urgent_reason: None | str
        if isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        elif isinstance(self.urgent_reason, str):
            urgent_reason = self.urgent_reason
        else:
            urgent_reason = self.urgent_reason

        channel: None | str
        if isinstance(self.channel, str):
            channel = self.channel
        elif isinstance(self.channel, str):
            channel = self.channel
        elif isinstance(self.channel, str):
            channel = self.channel
        else:
            channel = self.channel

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

        proposed_resolution: None | str
        proposed_resolution = self.proposed_resolution

        proposed_at: None | str
        if isinstance(self.proposed_at, datetime.datetime):
            proposed_at = self.proposed_at.isoformat()
        else:
            proposed_at = self.proposed_at

        billing_error = self.billing_error

        billing_period_end: None | str
        if isinstance(self.billing_period_end, datetime.date):
            billing_period_end = self.billing_period_end.isoformat()
        else:
            billing_period_end = self.billing_period_end

        billing_error_due_at: None | str
        if isinstance(self.billing_error_due_at, datetime.datetime):
            billing_error_due_at = self.billing_error_due_at.isoformat()
        else:
            billing_error_due_at = self.billing_error_due_at

        disputed_invoice: None | str
        disputed_invoice = self.disputed_invoice

        disputed_amount: None | str
        disputed_amount = self.disputed_amount

        accepted_at: None | str
        if isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        carry_out_due_at: None | str
        if isinstance(self.carry_out_due_at, datetime.datetime):
            carry_out_due_at = self.carry_out_due_at.isoformat()
        else:
            carry_out_due_at = self.carry_out_due_at

        carried_out_at: None | str
        if isinstance(self.carried_out_at, datetime.datetime):
            carried_out_at = self.carried_out_at.isoformat()
        else:
            carried_out_at = self.carried_out_at

        proposal_method: None | str
        if isinstance(self.proposal_method, str):
            proposal_method = self.proposal_method
        elif isinstance(self.proposal_method, str):
            proposal_method = self.proposal_method
        elif isinstance(self.proposal_method, str):
            proposal_method = self.proposal_method
        else:
            proposal_method = self.proposal_method

        proposal_reasons: None | str
        proposal_reasons = self.proposal_reasons

        respond_by: None | str
        if isinstance(self.respond_by, datetime.date):
            respond_by = self.respond_by.isoformat()
        else:
            respond_by = self.respond_by

        response: None | str
        if isinstance(self.response, str):
            response = self.response
        elif isinstance(self.response, str):
            response = self.response
        elif isinstance(self.response, str):
            response = self.response
        else:
            response = self.response

        response_at: None | str
        if isinstance(self.response_at, datetime.datetime):
            response_at = self.response_at.isoformat()
        else:
            response_at = self.response_at

        response_reason: None | str
        response_reason = self.response_reason

        in_writing_requested_at: None | str
        if isinstance(self.in_writing_requested_at, datetime.datetime):
            in_writing_requested_at = self.in_writing_requested_at.isoformat()
        else:
            in_writing_requested_at = self.in_writing_requested_at

        representative_name: None | str
        representative_name = self.representative_name

        representative_contact: None | str
        representative_contact = self.representative_contact

        investigation: None | str
        investigation = self.investigation

        agreed_actions: None | str
        agreed_actions = self.agreed_actions

        cause: None | str
        if isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        elif isinstance(self.cause, str):
            cause = self.cause
        else:
            cause = self.cause

        contact_attempts = []
        for contact_attempts_item_data in self.contact_attempts:
            contact_attempts_item = contact_attempts_item_data.to_dict()
            contact_attempts.append(contact_attempts_item)



        invited_at: None | str
        if isinstance(self.invited_at, datetime.datetime):
            invited_at = self.invited_at.isoformat()
        else:
            invited_at = self.invited_at

        invited_until: None | str
        if isinstance(self.invited_until, datetime.date):
            invited_until = self.invited_until.isoformat()
        else:
            invited_until = self.invited_until

        escalation_requested_at: None | str
        if isinstance(self.escalation_requested_at, datetime.datetime):
            escalation_requested_at = self.escalation_requested_at.isoformat()
        else:
            escalation_requested_at = self.escalation_requested_at

        escalation_advised_at: None | str
        if isinstance(self.escalation_advised_at, datetime.datetime):
            escalation_advised_at = self.escalation_advised_at.isoformat()
        else:
            escalation_advised_at = self.escalation_advised_at

        assessment_due_at: None | str
        if isinstance(self.assessment_due_at, datetime.datetime):
            assessment_due_at = self.assessment_due_at.isoformat()
        else:
            assessment_due_at = self.assessment_due_at

        assessed_at: None | str
        if isinstance(self.assessed_at, datetime.datetime):
            assessed_at = self.assessed_at.isoformat()
        else:
            assessed_at = self.assessed_at

        assessment: None | str
        if isinstance(self.assessment, str):
            assessment = self.assessment
        elif isinstance(self.assessment, str):
            assessment = self.assessment
        elif isinstance(self.assessment, str):
            assessment = self.assessment
        else:
            assessment = self.assessment

        assessment_reason: None | str
        assessment_reason = self.assessment_reason

        delay_cause: None | str
        delay_cause = self.delay_cause

        delayed_until: None | str
        if isinstance(self.delayed_until, datetime.datetime):
            delayed_until = self.delayed_until.isoformat()
        else:
            delayed_until = self.delayed_until

        delay_notified_at: None | str
        if isinstance(self.delay_notified_at, datetime.datetime):
            delay_notified_at = self.delay_notified_at.isoformat()
        else:
            delay_notified_at = self.delay_notified_at

        delay_advice_wanted = self.delay_advice_wanted

        ombudsman_information_due_at: None | str
        if isinstance(self.ombudsman_information_due_at, datetime.datetime):
            ombudsman_information_due_at = self.ombudsman_information_due_at.isoformat()
        else:
            ombudsman_information_due_at = self.ombudsman_information_due_at

        ombudsman_information_sent_at: None | str
        if isinstance(self.ombudsman_information_sent_at, datetime.datetime):
            ombudsman_information_sent_at = self.ombudsman_information_sent_at.isoformat()
        else:
            ombudsman_information_sent_at = self.ombudsman_information_sent_at

        close_basis: None | str
        if isinstance(self.close_basis, str):
            close_basis = self.close_basis
        elif isinstance(self.close_basis, str):
            close_basis = self.close_basis
        elif isinstance(self.close_basis, str):
            close_basis = self.close_basis
        else:
            close_basis = self.close_basis

        consent_at: None | str
        if isinstance(self.consent_at, datetime.datetime):
            consent_at = self.consent_at.isoformat()
        else:
            consent_at = self.consent_at

        consent_method: None | str
        if isinstance(self.consent_method, str):
            consent_method = self.consent_method
        elif isinstance(self.consent_method, str):
            consent_method = self.consent_method
        elif isinstance(self.consent_method, str):
            consent_method = self.consent_method
        else:
            consent_method = self.consent_method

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
            "urgentReason": urgent_reason,
            "channel": channel,
            "receivedAt": received_at,
            "acknowledgedAt": acknowledged_at,
            "acknowledgeDueAt": acknowledge_due_at,
            "urgentResponseDueAt": urgent_response_due_at,
            "resolutionDueAt": resolution_due_at,
            "proposedResolution": proposed_resolution,
            "proposedAt": proposed_at,
            "billingError": billing_error,
            "billingPeriodEnd": billing_period_end,
            "billingErrorDueAt": billing_error_due_at,
            "disputedInvoice": disputed_invoice,
            "disputedAmount": disputed_amount,
            "acceptedAt": accepted_at,
            "carryOutDueAt": carry_out_due_at,
            "carriedOutAt": carried_out_at,
            "proposalMethod": proposal_method,
            "proposalReasons": proposal_reasons,
            "respondBy": respond_by,
            "response": response,
            "responseAt": response_at,
            "responseReason": response_reason,
            "inWritingRequestedAt": in_writing_requested_at,
            "representativeName": representative_name,
            "representativeContact": representative_contact,
            "investigation": investigation,
            "agreedActions": agreed_actions,
            "cause": cause,
            "contactAttempts": contact_attempts,
            "invitedAt": invited_at,
            "invitedUntil": invited_until,
            "escalationRequestedAt": escalation_requested_at,
            "escalationAdvisedAt": escalation_advised_at,
            "assessmentDueAt": assessment_due_at,
            "assessedAt": assessed_at,
            "assessment": assessment,
            "assessmentReason": assessment_reason,
            "delayCause": delay_cause,
            "delayedUntil": delayed_until,
            "delayNotifiedAt": delay_notified_at,
            "delayAdviceWanted": delay_advice_wanted,
            "ombudsmanInformationDueAt": ombudsman_information_due_at,
            "ombudsmanInformationSentAt": ombudsman_information_sent_at,
            "closeBasis": close_basis,
            "consentAt": consent_at,
            "consentMethod": consent_method,
            "outcome": outcome,
            "tioReference": tio_reference,
            "tioDueAt": tio_due_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.complaint_contact_attempt import ComplaintContactAttempt # noqa: PLC0415
        d = dict(src_dict)
        urgent = d.pop("urgent")

        def _parse_urgent_reason(data: object) -> ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_urgent_reason_type_1 = check_complaint_urgent_reason_type_1(data)



                return componentsschemas_complaint_urgent_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_urgent_reason_type_2_type_1 = check_complaint_urgent_reason_type_2_type_1(data)



                return componentsschemas_complaint_urgent_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_complaint_urgent_reason_type_3_type_1 = check_complaint_urgent_reason_type_3_type_1(data)



                return componentsschemas_complaint_urgent_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ComplaintUrgentReasonType1 | ComplaintUrgentReasonType2Type1 | ComplaintUrgentReasonType3Type1 | None, data)

        urgent_reason = _parse_urgent_reason(d.pop("urgentReason"))


        def _parse_channel(data: object) -> None | TicketComplaintType0ChannelType1 | TicketComplaintType0ChannelType2Type1 | TicketComplaintType0ChannelType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_type_1 = check_ticket_complaint_type_0_channel_type_1(data)



                return channel_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_type_2_type_1 = check_ticket_complaint_type_0_channel_type_2_type_1(data)



                return channel_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_type_3_type_1 = check_ticket_complaint_type_0_channel_type_3_type_1(data)



                return channel_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0ChannelType1 | TicketComplaintType0ChannelType2Type1 | TicketComplaintType0ChannelType3Type1, data)

        channel = _parse_channel(d.pop("channel"))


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


        billing_error = d.pop("billingError")

        def _parse_billing_period_end(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_period_end_type_0 = datetime.date.fromisoformat(data)



                return billing_period_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        billing_period_end = _parse_billing_period_end(d.pop("billingPeriodEnd"))


        def _parse_billing_error_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billing_error_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return billing_error_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        billing_error_due_at = _parse_billing_error_due_at(d.pop("billingErrorDueAt"))


        def _parse_disputed_invoice(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        disputed_invoice = _parse_disputed_invoice(d.pop("disputedInvoice"))


        def _parse_disputed_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        disputed_amount = _parse_disputed_amount(d.pop("disputedAmount"))


        def _parse_accepted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)



                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        accepted_at = _parse_accepted_at(d.pop("acceptedAt"))


        def _parse_carry_out_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                carry_out_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return carry_out_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        carry_out_due_at = _parse_carry_out_due_at(d.pop("carryOutDueAt"))


        def _parse_carried_out_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                carried_out_at_type_0 = datetime.datetime.fromisoformat(data)



                return carried_out_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        carried_out_at = _parse_carried_out_at(d.pop("carriedOutAt"))


        def _parse_proposal_method(data: object) -> None | TicketComplaintType0ProposalMethodType1 | TicketComplaintType0ProposalMethodType2Type1 | TicketComplaintType0ProposalMethodType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposal_method_type_1 = check_ticket_complaint_type_0_proposal_method_type_1(data)



                return proposal_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposal_method_type_2_type_1 = check_ticket_complaint_type_0_proposal_method_type_2_type_1(data)



                return proposal_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                proposal_method_type_3_type_1 = check_ticket_complaint_type_0_proposal_method_type_3_type_1(data)



                return proposal_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0ProposalMethodType1 | TicketComplaintType0ProposalMethodType2Type1 | TicketComplaintType0ProposalMethodType3Type1, data)

        proposal_method = _parse_proposal_method(d.pop("proposalMethod"))


        def _parse_proposal_reasons(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        proposal_reasons = _parse_proposal_reasons(d.pop("proposalReasons"))


        def _parse_respond_by(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                respond_by_type_0 = datetime.date.fromisoformat(data)



                return respond_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        respond_by = _parse_respond_by(d.pop("respondBy"))


        def _parse_response(data: object) -> None | TicketComplaintType0ResponseType1 | TicketComplaintType0ResponseType2Type1 | TicketComplaintType0ResponseType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                response_type_1 = check_ticket_complaint_type_0_response_type_1(data)



                return response_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                response_type_2_type_1 = check_ticket_complaint_type_0_response_type_2_type_1(data)



                return response_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                response_type_3_type_1 = check_ticket_complaint_type_0_response_type_3_type_1(data)



                return response_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0ResponseType1 | TicketComplaintType0ResponseType2Type1 | TicketComplaintType0ResponseType3Type1, data)

        response = _parse_response(d.pop("response"))


        def _parse_response_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                response_at_type_0 = datetime.datetime.fromisoformat(data)



                return response_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        response_at = _parse_response_at(d.pop("responseAt"))


        def _parse_response_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        response_reason = _parse_response_reason(d.pop("responseReason"))


        def _parse_in_writing_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                in_writing_requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return in_writing_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        in_writing_requested_at = _parse_in_writing_requested_at(d.pop("inWritingRequestedAt"))


        def _parse_representative_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        representative_name = _parse_representative_name(d.pop("representativeName"))


        def _parse_representative_contact(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        representative_contact = _parse_representative_contact(d.pop("representativeContact"))


        def _parse_investigation(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        investigation = _parse_investigation(d.pop("investigation"))


        def _parse_agreed_actions(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        agreed_actions = _parse_agreed_actions(d.pop("agreedActions"))


        def _parse_cause(data: object) -> ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None:
            if data is None:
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
            return cast(ComplaintCauseType1 | ComplaintCauseType2Type1 | ComplaintCauseType3Type1 | None, data)

        cause = _parse_cause(d.pop("cause"))


        contact_attempts = []
        _contact_attempts = d.pop("contactAttempts")
        for contact_attempts_item_data in (_contact_attempts):
            contact_attempts_item = ComplaintContactAttempt.from_dict(contact_attempts_item_data)



            contact_attempts.append(contact_attempts_item)


        def _parse_invited_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invited_at_type_0 = datetime.datetime.fromisoformat(data)



                return invited_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        invited_at = _parse_invited_at(d.pop("invitedAt"))


        def _parse_invited_until(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invited_until_type_0 = datetime.date.fromisoformat(data)



                return invited_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        invited_until = _parse_invited_until(d.pop("invitedUntil"))


        def _parse_escalation_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                escalation_requested_at_type_0 = datetime.datetime.fromisoformat(data)



                return escalation_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        escalation_requested_at = _parse_escalation_requested_at(d.pop("escalationRequestedAt"))


        def _parse_escalation_advised_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                escalation_advised_at_type_0 = datetime.datetime.fromisoformat(data)



                return escalation_advised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        escalation_advised_at = _parse_escalation_advised_at(d.pop("escalationAdvisedAt"))


        def _parse_assessment_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return assessment_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        assessment_due_at = _parse_assessment_due_at(d.pop("assessmentDueAt"))


        def _parse_assessed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessed_at_type_0 = datetime.datetime.fromisoformat(data)



                return assessed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        assessed_at = _parse_assessed_at(d.pop("assessedAt"))


        def _parse_assessment(data: object) -> None | TicketComplaintType0AssessmentType1 | TicketComplaintType0AssessmentType2Type1 | TicketComplaintType0AssessmentType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_type_1 = check_ticket_complaint_type_0_assessment_type_1(data)



                return assessment_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_type_2_type_1 = check_ticket_complaint_type_0_assessment_type_2_type_1(data)



                return assessment_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assessment_type_3_type_1 = check_ticket_complaint_type_0_assessment_type_3_type_1(data)



                return assessment_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0AssessmentType1 | TicketComplaintType0AssessmentType2Type1 | TicketComplaintType0AssessmentType3Type1, data)

        assessment = _parse_assessment(d.pop("assessment"))


        def _parse_assessment_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        assessment_reason = _parse_assessment_reason(d.pop("assessmentReason"))


        def _parse_delay_cause(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        delay_cause = _parse_delay_cause(d.pop("delayCause"))


        def _parse_delayed_until(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delayed_until_type_0 = datetime.datetime.fromisoformat(data)



                return delayed_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        delayed_until = _parse_delayed_until(d.pop("delayedUntil"))


        def _parse_delay_notified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delay_notified_at_type_0 = datetime.datetime.fromisoformat(data)



                return delay_notified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        delay_notified_at = _parse_delay_notified_at(d.pop("delayNotifiedAt"))


        delay_advice_wanted = d.pop("delayAdviceWanted")

        def _parse_ombudsman_information_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ombudsman_information_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return ombudsman_information_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ombudsman_information_due_at = _parse_ombudsman_information_due_at(d.pop("ombudsmanInformationDueAt"))


        def _parse_ombudsman_information_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ombudsman_information_sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return ombudsman_information_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ombudsman_information_sent_at = _parse_ombudsman_information_sent_at(d.pop("ombudsmanInformationSentAt"))


        def _parse_close_basis(data: object) -> None | TicketComplaintType0CloseBasisType1 | TicketComplaintType0CloseBasisType2Type1 | TicketComplaintType0CloseBasisType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                close_basis_type_1 = check_ticket_complaint_type_0_close_basis_type_1(data)



                return close_basis_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                close_basis_type_2_type_1 = check_ticket_complaint_type_0_close_basis_type_2_type_1(data)



                return close_basis_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                close_basis_type_3_type_1 = check_ticket_complaint_type_0_close_basis_type_3_type_1(data)



                return close_basis_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0CloseBasisType1 | TicketComplaintType0CloseBasisType2Type1 | TicketComplaintType0CloseBasisType3Type1, data)

        close_basis = _parse_close_basis(d.pop("closeBasis"))


        def _parse_consent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                consent_at_type_0 = datetime.datetime.fromisoformat(data)



                return consent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        consent_at = _parse_consent_at(d.pop("consentAt"))


        def _parse_consent_method(data: object) -> None | TicketComplaintType0ConsentMethodType1 | TicketComplaintType0ConsentMethodType2Type1 | TicketComplaintType0ConsentMethodType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                consent_method_type_1 = check_ticket_complaint_type_0_consent_method_type_1(data)



                return consent_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                consent_method_type_2_type_1 = check_ticket_complaint_type_0_consent_method_type_2_type_1(data)



                return consent_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                consent_method_type_3_type_1 = check_ticket_complaint_type_0_consent_method_type_3_type_1(data)



                return consent_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0ConsentMethodType1 | TicketComplaintType0ConsentMethodType2Type1 | TicketComplaintType0ConsentMethodType3Type1, data)

        consent_method = _parse_consent_method(d.pop("consentMethod"))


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
            urgent_reason=urgent_reason,
            channel=channel,
            received_at=received_at,
            acknowledged_at=acknowledged_at,
            acknowledge_due_at=acknowledge_due_at,
            urgent_response_due_at=urgent_response_due_at,
            resolution_due_at=resolution_due_at,
            proposed_resolution=proposed_resolution,
            proposed_at=proposed_at,
            billing_error=billing_error,
            billing_period_end=billing_period_end,
            billing_error_due_at=billing_error_due_at,
            disputed_invoice=disputed_invoice,
            disputed_amount=disputed_amount,
            accepted_at=accepted_at,
            carry_out_due_at=carry_out_due_at,
            carried_out_at=carried_out_at,
            proposal_method=proposal_method,
            proposal_reasons=proposal_reasons,
            respond_by=respond_by,
            response=response,
            response_at=response_at,
            response_reason=response_reason,
            in_writing_requested_at=in_writing_requested_at,
            representative_name=representative_name,
            representative_contact=representative_contact,
            investigation=investigation,
            agreed_actions=agreed_actions,
            cause=cause,
            contact_attempts=contact_attempts,
            invited_at=invited_at,
            invited_until=invited_until,
            escalation_requested_at=escalation_requested_at,
            escalation_advised_at=escalation_advised_at,
            assessment_due_at=assessment_due_at,
            assessed_at=assessed_at,
            assessment=assessment,
            assessment_reason=assessment_reason,
            delay_cause=delay_cause,
            delayed_until=delayed_until,
            delay_notified_at=delay_notified_at,
            delay_advice_wanted=delay_advice_wanted,
            ombudsman_information_due_at=ombudsman_information_due_at,
            ombudsman_information_sent_at=ombudsman_information_sent_at,
            close_basis=close_basis,
            consent_at=consent_at,
            consent_method=consent_method,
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
