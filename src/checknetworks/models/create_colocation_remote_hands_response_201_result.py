from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_category import check_ticket_category
from ..models.ticket_category import TicketCategory
from ..models.ticket_summary_priority import check_ticket_summary_priority
from ..models.ticket_summary_priority import TicketSummaryPriority
from ..models.ticket_summary_status import check_ticket_summary_status
from ..models.ticket_summary_status import TicketSummaryStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.ticket_complaint_type_0 import TicketComplaintType0
  from ..models.ticket_csat_type_0 import TicketCsatType0
  from ..models.ticket_escalation_type_0 import TicketEscalationType0
  from ..models.ticket_fault_type_0 import TicketFaultType0
  from ..models.ticket_message import TicketMessage
  from ..models.ticket_summary_related_service_type_0 import TicketSummaryRelatedServiceType0
  from ..models.ticket_summary_resolve_blocked_reason_type_0 import TicketSummaryResolveBlockedReasonType0





T = TypeVar("T", bound="CreateColocationRemoteHandsResponse201Result")



@_attrs_define
class CreateColocationRemoteHandsResponse201Result:
    """ 
        Attributes:
            reference (str): The public ticket reference, e.g. `INC-7K3F9Q`. Use this to address the ticket in all other
                endpoints. Example: INC-7K3F9Q.
            subject (str):  Example: Service down at Head Office.
            status (TicketSummaryStatus): `open` and `pending` are active states. `resolved` and `closed` are closed out.
                `pending` means we are waiting for your reply (the portal and our emails show it as Awaiting Your Reply), and
                the response time clock is stopped until you reply. Replying to a resolved ticket re-opens it. Replying to a
                closed ticket opens a new ticket linked to it.
            priority (TicketSummaryPriority):
            category (TicketCategory): The ticket's category. It says what kind of work the ticket is. We use it
                for routing, and you can filter the list by it.

                The same values apply everywhere a category appears, which is the filter,
                create and the ticket body. The values you may send are exactly the values
                you can be returned.

                `security_incident` is its own category. It is not a technical ticket with a
                note.

                `remote_hands` is on-site hands-and-eyes work at a facility.
                `scam_traceback` is a scam-call traceback handed to a wholesale client to
                continue tracing their own end customer. We raise both of these, and they
                appear on your tickets. An integration that filters the list must expect
                them. `scam_report` is yours to raise. Use it for a scam call or SMS, or a
                spoofed number, reported by you or your customer. `feedback` is feedback
                or a complaint about us. The category does not by itself make the ticket a
                complaint: we flag one that is. `site_visit` is a colocation site visit you
                asked for with `POST /colocation/services/{id}/visits`; we approve or
                decline it on the ticket.
            related_service (None | TicketSummaryRelatedServiceType0): What the ticket is linked to, by the same public
                reference `POST /tickets` takes. That is a data service's PRI (its AVC when it has none), a trunk's SIP username
                (its id when it has none), a number in E.164 without the `+`, or an invoice number. Null when the ticket is
                linked to none of these.
            is_complaint (bool): Whether the ticket is a complaint. `complaint` carries its deadlines.
            complaint (None | TicketComplaintType0): The complaint and its clocks. Null when the ticket is not a complaint.
                A complaint about one of your end users is yours to handle under the Telecommunications Consumer Complaints
                Handling Standard. Acknowledge it by `acknowledgeDueAt`. Answer an urgent one by `urgentResponseDueAt`. Resolve
                it by `resolutionDueAt`. Answer a TIO case by `tioDueAt`. The due times count in working days from when the
                complaint was received.
            awaiting_customer_reply (bool): True while the ticket is `pending`, waiting on your reply.
            can_resolve (bool): Whether `PATCH` with `status=resolved` would succeed now.
            resolve_blocked_reason (None | TicketSummaryResolveBlockedReasonType0): Why the ticket cannot be resolved now.
                Null when it can. A refused resolve answers 422 with the same `code`.
            can_reopen (bool): Whether `PATCH` with `status=open` would re-open the ticket. It can only when the ticket is
                resolved or closed.
            fault (None | TicketFaultType0): A fault ticket's fields, as raised with `POST /tickets`. Null on a ticket that
                is not a fault ticket.
            escalation (None | TicketEscalationType0): Your latest escalation with `POST /tickets/{ticketRef}/escalate`;
                null until you escalate. Each one is also on the thread.
            first_response_due_at (datetime.datetime | None): When our first response is due, under your support targets.
                The clock counts business hours (around the clock for an `urgent` ticket) and stops while the ticket is
                `pending`.
            resolution_due_at (datetime.datetime | None): When we aim to resolve the ticket, on the same clock. A
                complaint's own resolution deadline is `complaint.resolutionDueAt`.
            messages (list[TicketMessage]): The public conversation thread, oldest first. Internal Check Networks notes are
                never included.
            price_ex_gst (None | str): Your listed rate for remote hands, in dollars ex GST, per incident. Null when your
                price books set none: we quote on the ticket. Example: 120.00.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines and Teams Direct Routing services count as one kind, so a trunk
                and a line cannot share one either. A port in takes one too, kept for the port. The list's `externalRef` filter
                matches it exactly. Set it on create or with PATCH, on create only for a port in, or on an SMS sender request
                when you ask for the sender. Send null to clear it. Null when none is set. Example: CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            end_user (None | str | Unset): The end user the ticket is about, by its public number. Null when the ticket is
                your own. Example: 100042.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | None | Unset): When the ticket last changed, in UTC.
            last_activity_at (datetime.datetime | Unset): Updated on every message and state change. The list sorts by this,
                newest first.
            resolved_at (datetime.datetime | None | Unset):
            closed_at (datetime.datetime | None | Unset):
            csat (None | TicketCsatType0 | Unset): Your satisfaction rating, once submitted.
     """

    reference: str
    subject: str
    status: TicketSummaryStatus
    priority: TicketSummaryPriority
    category: TicketCategory
    related_service: None | TicketSummaryRelatedServiceType0
    is_complaint: bool
    complaint: None | TicketComplaintType0
    awaiting_customer_reply: bool
    can_resolve: bool
    resolve_blocked_reason: None | TicketSummaryResolveBlockedReasonType0
    can_reopen: bool
    fault: None | TicketFaultType0
    escalation: None | TicketEscalationType0
    first_response_due_at: datetime.datetime | None
    resolution_due_at: datetime.datetime | None
    messages: list[TicketMessage]
    price_ex_gst: None | str
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    end_user: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    last_activity_at: datetime.datetime | Unset = UNSET
    resolved_at: datetime.datetime | None | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    csat: None | TicketCsatType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.ticket_complaint_type_0 import TicketComplaintType0 # noqa: PLC0415
        from ..models.ticket_csat_type_0 import TicketCsatType0 # noqa: PLC0415
        from ..models.ticket_escalation_type_0 import TicketEscalationType0 # noqa: PLC0415
        from ..models.ticket_fault_type_0 import TicketFaultType0 # noqa: PLC0415
        from ..models.ticket_message import TicketMessage # noqa: PLC0415
        from ..models.ticket_summary_related_service_type_0 import TicketSummaryRelatedServiceType0 # noqa: PLC0415
        from ..models.ticket_summary_resolve_blocked_reason_type_0 import TicketSummaryResolveBlockedReasonType0 # noqa: PLC0415
        reference = self.reference

        subject = self.subject

        status: str = self.status

        priority: str = self.priority

        category: str = self.category

        related_service: dict[str, Any] | None
        if isinstance(self.related_service, TicketSummaryRelatedServiceType0):
            related_service = self.related_service.to_dict()
        else:
            related_service = self.related_service

        is_complaint = self.is_complaint

        complaint: dict[str, Any] | None
        if isinstance(self.complaint, TicketComplaintType0):
            complaint = self.complaint.to_dict()
        else:
            complaint = self.complaint

        awaiting_customer_reply = self.awaiting_customer_reply

        can_resolve = self.can_resolve

        resolve_blocked_reason: dict[str, Any] | None
        if isinstance(self.resolve_blocked_reason, TicketSummaryResolveBlockedReasonType0):
            resolve_blocked_reason = self.resolve_blocked_reason.to_dict()
        else:
            resolve_blocked_reason = self.resolve_blocked_reason

        can_reopen = self.can_reopen

        fault: dict[str, Any] | None
        if isinstance(self.fault, TicketFaultType0):
            fault = self.fault.to_dict()
        else:
            fault = self.fault

        escalation: dict[str, Any] | None
        if isinstance(self.escalation, TicketEscalationType0):
            escalation = self.escalation.to_dict()
        else:
            escalation = self.escalation

        first_response_due_at: None | str
        if isinstance(self.first_response_due_at, datetime.datetime):
            first_response_due_at = self.first_response_due_at.isoformat()
        else:
            first_response_due_at = self.first_response_due_at

        resolution_due_at: None | str
        if isinstance(self.resolution_due_at, datetime.datetime):
            resolution_due_at = self.resolution_due_at.isoformat()
        else:
            resolution_due_at = self.resolution_due_at

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)



        price_ex_gst: None | str
        price_ex_gst = self.price_ex_gst

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        last_activity_at: str | Unset = UNSET
        if not isinstance(self.last_activity_at, Unset):
            last_activity_at = self.last_activity_at.isoformat()

        resolved_at: None | str | Unset
        if isinstance(self.resolved_at, Unset):
            resolved_at = UNSET
        elif isinstance(self.resolved_at, datetime.datetime):
            resolved_at = self.resolved_at.isoformat()
        else:
            resolved_at = self.resolved_at

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        csat: dict[str, Any] | None | Unset
        if isinstance(self.csat, Unset):
            csat = UNSET
        elif isinstance(self.csat, TicketCsatType0):
            csat = self.csat.to_dict()
        else:
            csat = self.csat


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reference": reference,
            "subject": subject,
            "status": status,
            "priority": priority,
            "category": category,
            "relatedService": related_service,
            "isComplaint": is_complaint,
            "complaint": complaint,
            "awaitingCustomerReply": awaiting_customer_reply,
            "canResolve": can_resolve,
            "resolveBlockedReason": resolve_blocked_reason,
            "canReopen": can_reopen,
            "fault": fault,
            "escalation": escalation,
            "firstResponseDueAt": first_response_due_at,
            "resolutionDueAt": resolution_due_at,
            "messages": messages,
            "priceExGst": price_ex_gst,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if last_activity_at is not UNSET:
            field_dict["lastActivityAt"] = last_activity_at
        if resolved_at is not UNSET:
            field_dict["resolvedAt"] = resolved_at
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if csat is not UNSET:
            field_dict["csat"] = csat

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.ticket_complaint_type_0 import TicketComplaintType0 # noqa: PLC0415
        from ..models.ticket_csat_type_0 import TicketCsatType0 # noqa: PLC0415
        from ..models.ticket_escalation_type_0 import TicketEscalationType0 # noqa: PLC0415
        from ..models.ticket_fault_type_0 import TicketFaultType0 # noqa: PLC0415
        from ..models.ticket_message import TicketMessage # noqa: PLC0415
        from ..models.ticket_summary_related_service_type_0 import TicketSummaryRelatedServiceType0 # noqa: PLC0415
        from ..models.ticket_summary_resolve_blocked_reason_type_0 import TicketSummaryResolveBlockedReasonType0 # noqa: PLC0415
        d = dict(src_dict)
        reference = d.pop("reference")

        subject = d.pop("subject")

        status = check_ticket_summary_status(d.pop("status"))




        priority = check_ticket_summary_priority(d.pop("priority"))




        category = check_ticket_category(d.pop("category"))




        def _parse_related_service(data: object) -> None | TicketSummaryRelatedServiceType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                related_service_type_0 = TicketSummaryRelatedServiceType0.from_dict(data)



                return related_service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketSummaryRelatedServiceType0, data)

        related_service = _parse_related_service(d.pop("relatedService"))


        is_complaint = d.pop("isComplaint")

        def _parse_complaint(data: object) -> None | TicketComplaintType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_complaint_type_0 = TicketComplaintType0.from_dict(data)



                return componentsschemas_ticket_complaint_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketComplaintType0, data)

        complaint = _parse_complaint(d.pop("complaint"))


        awaiting_customer_reply = d.pop("awaitingCustomerReply")

        can_resolve = d.pop("canResolve")

        def _parse_resolve_blocked_reason(data: object) -> None | TicketSummaryResolveBlockedReasonType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                resolve_blocked_reason_type_0 = TicketSummaryResolveBlockedReasonType0.from_dict(data)



                return resolve_blocked_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketSummaryResolveBlockedReasonType0, data)

        resolve_blocked_reason = _parse_resolve_blocked_reason(d.pop("resolveBlockedReason"))


        can_reopen = d.pop("canReopen")

        def _parse_fault(data: object) -> None | TicketFaultType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_fault_type_0 = TicketFaultType0.from_dict(data)



                return componentsschemas_ticket_fault_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketFaultType0, data)

        fault = _parse_fault(d.pop("fault"))


        def _parse_escalation(data: object) -> None | TicketEscalationType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                escalation_type_0 = TicketEscalationType0.from_dict(data)



                return escalation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketEscalationType0, data)

        escalation = _parse_escalation(d.pop("escalation"))


        def _parse_first_response_due_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_response_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_response_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_response_due_at = _parse_first_response_due_at(d.pop("firstResponseDueAt"))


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


        messages = []
        _messages = d.pop("messages")
        for messages_item_data in (_messages):
            messages_item = TicketMessage.from_dict(messages_item_data)



            messages.append(messages_item)


        def _parse_price_ex_gst(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        price_ex_gst = _parse_price_ex_gst(d.pop("priceExGst"))


        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata,  Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)




        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        _last_activity_at = d.pop("lastActivityAt", UNSET)
        last_activity_at: datetime.datetime | Unset
        if isinstance(_last_activity_at,  Unset):
            last_activity_at = UNSET
        else:
            last_activity_at = datetime.datetime.fromisoformat(_last_activity_at)




        def _parse_resolved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resolved_at_type_0 = datetime.datetime.fromisoformat(data)



                return resolved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resolved_at = _parse_resolved_at(d.pop("resolvedAt", UNSET))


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


        def _parse_csat(data: object) -> None | TicketCsatType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                csat_type_0 = TicketCsatType0.from_dict(data)



                return csat_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketCsatType0 | Unset, data)

        csat = _parse_csat(d.pop("csat", UNSET))


        create_colocation_remote_hands_response_201_result = cls(
            reference=reference,
            subject=subject,
            status=status,
            priority=priority,
            category=category,
            related_service=related_service,
            is_complaint=is_complaint,
            complaint=complaint,
            awaiting_customer_reply=awaiting_customer_reply,
            can_resolve=can_resolve,
            resolve_blocked_reason=resolve_blocked_reason,
            can_reopen=can_reopen,
            fault=fault,
            escalation=escalation,
            first_response_due_at=first_response_due_at,
            resolution_due_at=resolution_due_at,
            messages=messages,
            price_ex_gst=price_ex_gst,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            created_at=created_at,
            updated_at=updated_at,
            last_activity_at=last_activity_at,
            resolved_at=resolved_at,
            closed_at=closed_at,
            csat=csat,
        )


        create_colocation_remote_hands_response_201_result.additional_properties = d
        return create_colocation_remote_hands_response_201_result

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
