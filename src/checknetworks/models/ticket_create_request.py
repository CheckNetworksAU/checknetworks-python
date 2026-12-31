from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_category import check_ticket_category
from ..models.ticket_category import TicketCategory
from ..models.ticket_create_request_priority import check_ticket_create_request_priority
from ..models.ticket_create_request_priority import TicketCreateRequestPriority
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata
  from ..models.ticket_create_request_complaint_type_0 import TicketCreateRequestComplaintType0
  from ..models.ticket_create_request_fault_type_0 import TicketCreateRequestFaultType0
  from ..models.ticket_create_request_related_service_type_0 import TicketCreateRequestRelatedServiceType0





T = TypeVar("T", bound="TicketCreateRequest")



@_attrs_define
class TicketCreateRequest:
    """ 
        Attributes:
            subject (str):  Example: Service down at Head Office.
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
            body (str): The opening message, as Markdown.
            priority (TicketCreateRequestPriority | Unset):  Default: 'normal'.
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
            end_user (None | str | Unset): The end user the ticket is about, by its public number. It must be one of your
                end users that is not archived. Any other number is a 422. Omitted or null raises the ticket as your own.
                Example: 100042.
            partner (None | str | Unset): The partner to record the ticket for, by the id `GET /partners` gives. That
                partner can then read the ticket and reply to it in your portal. An id that is not one of your partners is a
                422. Example: 3f2b8c1e-6d47-4b0a-9a51-7c2e5d8f9b10.
            related_service (None | TicketCreateRequestRelatedServiceType0 | Unset): Optionally link the ticket to one of
                your services, or to one of your invoices for a billing question. We check the reference against your account. A
                service being set up or suspended can be named. One that has ended is a 422 on `relatedService.ref`. Beside
                `complaint`, a service must be one of that end user's own. Any other is a 422 on `relatedService.ref`.
            is_complaint (bool | Unset): Raise the ticket as a complaint. Its deadlines start from now, as `POST
                /tickets/{ticketRef}/complaint` would start them. Default: False.
            complaint_urgent (bool | Unset): With `isComplaint`, raise it as an urgent complaint. Ignored without it.
                Default: False.
            complaint (None | TicketCreateRequestComplaintType0 | Unset): Log a complaint your end user made to you by
                phone, letter or in person. Send `endUser` too, and `channel` inside this. Send `relatedService` to say which of
                their services it is about. The ticket is then your end user's own: they see it in your portal, you handle it,
                and we email them the acknowledgement in your name. A safety complaint (an `urgentReason` of `safety_threat`) is
                never emailed or shown to them, so tell them yourself. `isComplaint` and `complaintUrgent` are ignored beside
                it: on their own they raise your complaint about us.
            fault (None | TicketCreateRequestFaultType0 | Unset): The fault, on a `technical` ticket about a data service,
                trunk or number. It is required there, and refused on any other ticket. There is no limit on open fault tickets
                for one service unless we set one. A service at the limit is refused with `fault_ticket_limit`. Add to the open
                ticket instead.
     """

    subject: str
    category: TicketCategory
    body: str
    priority: TicketCreateRequestPriority | Unset = 'normal'
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    end_user: None | str | Unset = UNSET
    partner: None | str | Unset = UNSET
    related_service: None | TicketCreateRequestRelatedServiceType0 | Unset = UNSET
    is_complaint: bool | Unset = False
    complaint_urgent: bool | Unset = False
    complaint: None | TicketCreateRequestComplaintType0 | Unset = UNSET
    fault: None | TicketCreateRequestFaultType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.ticket_create_request_complaint_type_0 import TicketCreateRequestComplaintType0 # noqa: PLC0415
        from ..models.ticket_create_request_fault_type_0 import TicketCreateRequestFaultType0 # noqa: PLC0415
        from ..models.ticket_create_request_related_service_type_0 import TicketCreateRequestRelatedServiceType0 # noqa: PLC0415
        subject = self.subject

        category: str = self.category

        body = self.body

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority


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

        partner: None | str | Unset
        if isinstance(self.partner, Unset):
            partner = UNSET
        else:
            partner = self.partner

        related_service: dict[str, Any] | None | Unset
        if isinstance(self.related_service, Unset):
            related_service = UNSET
        elif isinstance(self.related_service, TicketCreateRequestRelatedServiceType0):
            related_service = self.related_service.to_dict()
        else:
            related_service = self.related_service

        is_complaint = self.is_complaint

        complaint_urgent = self.complaint_urgent

        complaint: dict[str, Any] | None | Unset
        if isinstance(self.complaint, Unset):
            complaint = UNSET
        elif isinstance(self.complaint, TicketCreateRequestComplaintType0):
            complaint = self.complaint.to_dict()
        else:
            complaint = self.complaint

        fault: dict[str, Any] | None | Unset
        if isinstance(self.fault, Unset):
            fault = UNSET
        elif isinstance(self.fault, TicketCreateRequestFaultType0):
            fault = self.fault.to_dict()
        else:
            fault = self.fault


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "subject": subject,
            "category": category,
            "body": body,
        })
        if priority is not UNSET:
            field_dict["priority"] = priority
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if partner is not UNSET:
            field_dict["partner"] = partner
        if related_service is not UNSET:
            field_dict["relatedService"] = related_service
        if is_complaint is not UNSET:
            field_dict["isComplaint"] = is_complaint
        if complaint_urgent is not UNSET:
            field_dict["complaintUrgent"] = complaint_urgent
        if complaint is not UNSET:
            field_dict["complaint"] = complaint
        if fault is not UNSET:
            field_dict["fault"] = fault

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        from ..models.ticket_create_request_complaint_type_0 import TicketCreateRequestComplaintType0 # noqa: PLC0415
        from ..models.ticket_create_request_fault_type_0 import TicketCreateRequestFaultType0 # noqa: PLC0415
        from ..models.ticket_create_request_related_service_type_0 import TicketCreateRequestRelatedServiceType0 # noqa: PLC0415
        d = dict(src_dict)
        subject = d.pop("subject")

        category = check_ticket_category(d.pop("category"))




        body = d.pop("body")

        _priority = d.pop("priority", UNSET)
        priority: TicketCreateRequestPriority | Unset
        if isinstance(_priority,  Unset):
            priority = UNSET
        else:
            priority = check_ticket_create_request_priority(_priority)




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


        def _parse_partner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner = _parse_partner(d.pop("partner", UNSET))


        def _parse_related_service(data: object) -> None | TicketCreateRequestRelatedServiceType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                related_service_type_0 = TicketCreateRequestRelatedServiceType0.from_dict(data)



                return related_service_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketCreateRequestRelatedServiceType0 | Unset, data)

        related_service = _parse_related_service(d.pop("relatedService", UNSET))


        is_complaint = d.pop("isComplaint", UNSET)

        complaint_urgent = d.pop("complaintUrgent", UNSET)

        def _parse_complaint(data: object) -> None | TicketCreateRequestComplaintType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                complaint_type_0 = TicketCreateRequestComplaintType0.from_dict(data)



                return complaint_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketCreateRequestComplaintType0 | Unset, data)

        complaint = _parse_complaint(d.pop("complaint", UNSET))


        def _parse_fault(data: object) -> None | TicketCreateRequestFaultType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fault_type_0 = TicketCreateRequestFaultType0.from_dict(data)



                return fault_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketCreateRequestFaultType0 | Unset, data)

        fault = _parse_fault(d.pop("fault", UNSET))


        ticket_create_request = cls(
            subject=subject,
            category=category,
            body=body,
            priority=priority,
            external_ref=external_ref,
            metadata=metadata,
            end_user=end_user,
            partner=partner,
            related_service=related_service,
            is_complaint=is_complaint,
            complaint_urgent=complaint_urgent,
            complaint=complaint,
            fault=fault,
        )


        ticket_create_request.additional_properties = d
        return ticket_create_request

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
