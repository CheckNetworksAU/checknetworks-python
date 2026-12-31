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
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.ticket_complaint_type_0 import TicketComplaintType0
  from ..models.ticket_outage_complaint_type_0 import TicketOutageComplaintType0
  from ..models.ticket_summary_related_service_type_0 import TicketSummaryRelatedServiceType0
  from ..models.ticket_summary_resolve_blocked_reason_type_0 import TicketSummaryResolveBlockedReasonType0





T = TypeVar("T", bound="TicketSummary")



@_attrs_define
class TicketSummary:
    """ A support ticket header (list projection).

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
                decline it on the ticket. `life_threatening` is a communication that
                threatens someone's life. It is always `urgent` and pages our on-call person
                at any hour. Report one with `POST /life-threatening-reports`.
            related_service (None | TicketSummaryRelatedServiceType0): What the ticket is linked to, by the same public
                reference `POST /tickets` takes. That is a data service's PRI (its AVC when it has none), a trunk's or a
                Residential Line's SIP username (its id when it has none), a Teams Direct Routing service's label, a number in
                E.164 without the `+`, an IP transit service's service number, an invoice number, or the id of any other kind of
                service. Null when the ticket is linked to none of these.
            is_complaint (bool): Whether the ticket is a complaint. `complaint` carries its deadlines. A network outage
                complaint is `false` here, and is in `outageComplaint`.
            complaint (None | TicketComplaintType0): The complaint and its clocks. Null when the ticket is not a complaint.
                A complaint about one of your end users is yours to handle under the Telecommunications Consumer Complaints
                Handling Standard. Acknowledge it by `acknowledgeDueAt`. When they ask for priority or escalation, advise them
                by `urgentResponseDueAt` and assess it by `assessmentDueAt`. Propose a resolution by `resolutionDueAt`, and fix
                a billing error by `billingErrorDueAt`. Answer a TIO case by `tioDueAt`. The acknowledgement and resolution
                times count in working days from when the complaint was received.
            outage_complaint (None | TicketOutageComplaintType0): Your end user's report that their service isn't working,
                and the network outage complaint it became. Null on a ticket that reports no such thing, and on your own tickets
                to us.
            awaiting_customer_reply (bool): True while the ticket is `pending`, waiting on your reply.
            can_resolve (bool): Whether `PATCH` with `status=resolved` would succeed now.
            resolve_blocked_reason (None | TicketSummaryResolveBlockedReasonType0): Why the ticket cannot be resolved now.
                Null when it can. A refused resolve answers 422 with the same `code`.
            can_reopen (bool): Whether `PATCH` with `status=open` would re-open the ticket. It can only when the ticket is
                resolved or closed.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | Unset): Your own key-value pairs on this object. You can set at most 20 keys. Each key can
                be up to 40 letters, digits, `_`, `.` or `-`. Each value is text of up to 255 characters. We store them and send
                them back on reads and webhooks. We never act on them. A map you send replaces the one we hold. Send `{}` or
                null to clear it. An empty object when none is set. Example: {'costCentre': 'BNE-04', 'salesRep': 'jlee'}.
            brand (None | Unset | UUID): The brand it belongs to, by its id from `GET /brands`. Null when it belongs to no
                brand. Example: 0b8f6c1e-52a4-4a7f-9b1d-3c2e7d5f9a10.
            end_user (None | str | Unset): The end user the ticket is about, by its public number. Null when the ticket is
                your own. Example: 100042.
            partner (None | str | Unset): The partner the ticket is recorded for, by the id `GET /partners` gives. Null when
                it is recorded for none. Your end users are never shown it. Example: 3f2b8c1e-6d47-4b0a-9a51-7c2e5d8f9b10.
            partner_name (None | str | Unset): The partner's name. It stays on the ticket after you remove the partner.
                Example: Alex Nguyen.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | None | Unset): When the ticket last changed, in UTC.
            last_activity_at (datetime.datetime | Unset): Updated on every message and state change. The list sorts by this,
                newest first.
     """

    reference: str
    subject: str
    status: TicketSummaryStatus
    priority: TicketSummaryPriority
    category: TicketCategory
    related_service: None | TicketSummaryRelatedServiceType0
    is_complaint: bool
    complaint: None | TicketComplaintType0
    outage_complaint: None | TicketOutageComplaintType0
    awaiting_customer_reply: bool
    can_resolve: bool
    resolve_blocked_reason: None | TicketSummaryResolveBlockedReasonType0
    can_reopen: bool
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    brand: None | Unset | UUID = UNSET
    end_user: None | str | Unset = UNSET
    partner: None | str | Unset = UNSET
    partner_name: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    last_activity_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.ticket_complaint_type_0 import TicketComplaintType0 # noqa: PLC0415
        from ..models.ticket_outage_complaint_type_0 import TicketOutageComplaintType0 # noqa: PLC0415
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

        outage_complaint: dict[str, Any] | None
        if isinstance(self.outage_complaint, TicketOutageComplaintType0):
            outage_complaint = self.outage_complaint.to_dict()
        else:
            outage_complaint = self.outage_complaint

        awaiting_customer_reply = self.awaiting_customer_reply

        can_resolve = self.can_resolve

        resolve_blocked_reason: dict[str, Any] | None
        if isinstance(self.resolve_blocked_reason, TicketSummaryResolveBlockedReasonType0):
            resolve_blocked_reason = self.resolve_blocked_reason.to_dict()
        else:
            resolve_blocked_reason = self.resolve_blocked_reason

        can_reopen = self.can_reopen

        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        elif isinstance(self.brand, UUID):
            brand = str(self.brand)
        else:
            brand = self.brand

        end_user: None | str | Unset
        if isinstance(self.end_user, Unset):
            end_user = UNSET
        else:
            end_user = self.end_user

        partner: None | str | Unset
        if isinstance(self.partner, Unset):
            partner = UNSET
        else:
            partner = self.partner

        partner_name: None | str | Unset
        if isinstance(self.partner_name, Unset):
            partner_name = UNSET
        else:
            partner_name = self.partner_name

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
            "outageComplaint": outage_complaint,
            "awaitingCustomerReply": awaiting_customer_reply,
            "canResolve": can_resolve,
            "resolveBlockedReason": resolve_blocked_reason,
            "canReopen": can_reopen,
        })
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if brand is not UNSET:
            field_dict["brand"] = brand
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if partner is not UNSET:
            field_dict["partner"] = partner
        if partner_name is not UNSET:
            field_dict["partnerName"] = partner_name
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if last_activity_at is not UNSET:
            field_dict["lastActivityAt"] = last_activity_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.ticket_complaint_type_0 import TicketComplaintType0 # noqa: PLC0415
        from ..models.ticket_outage_complaint_type_0 import TicketOutageComplaintType0 # noqa: PLC0415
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


        def _parse_outage_complaint(data: object) -> None | TicketOutageComplaintType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_outage_complaint_type_0 = TicketOutageComplaintType0.from_dict(data)



                return componentsschemas_ticket_outage_complaint_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketOutageComplaintType0, data)

        outage_complaint = _parse_outage_complaint(d.pop("outageComplaint"))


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




        def _parse_brand(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_brand_id_type_0 = UUID(data)



                return componentsschemas_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        brand = _parse_brand(d.pop("brand", UNSET))


        def _parse_end_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end_user = _parse_end_user(d.pop("endUser", UNSET))


        def _parse_partner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner = _parse_partner(d.pop("partner", UNSET))


        def _parse_partner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_name = _parse_partner_name(d.pop("partnerName", UNSET))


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




        ticket_summary = cls(
            reference=reference,
            subject=subject,
            status=status,
            priority=priority,
            category=category,
            related_service=related_service,
            is_complaint=is_complaint,
            complaint=complaint,
            outage_complaint=outage_complaint,
            awaiting_customer_reply=awaiting_customer_reply,
            can_resolve=can_resolve,
            resolve_blocked_reason=resolve_blocked_reason,
            can_reopen=can_reopen,
            external_ref=external_ref,
            metadata=metadata,
            brand=brand,
            end_user=end_user,
            partner=partner,
            partner_name=partner_name,
            created_at=created_at,
            updated_at=updated_at,
            last_activity_at=last_activity_at,
        )


        ticket_summary.additional_properties = d
        return ticket_summary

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
