from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.first_contact_reason_type_1 import check_first_contact_reason_type_1
from ..models.first_contact_reason_type_1 import FirstContactReasonType1
from ..models.first_contact_reason_type_2_type_1 import check_first_contact_reason_type_2_type_1
from ..models.first_contact_reason_type_2_type_1 import FirstContactReasonType2Type1
from ..models.first_contact_reason_type_3_type_1 import check_first_contact_reason_type_3_type_1
from ..models.first_contact_reason_type_3_type_1 import FirstContactReasonType3Type1
from ..models.patch_ticket_body_complaint_outcome import check_patch_ticket_body_complaint_outcome
from ..models.patch_ticket_body_complaint_outcome import PatchTicketBodyComplaintOutcome
from ..models.patch_ticket_body_priority import check_patch_ticket_body_priority
from ..models.patch_ticket_body_priority import PatchTicketBodyPriority
from ..models.patch_ticket_body_status import check_patch_ticket_body_status
from ..models.patch_ticket_body_status import PatchTicketBodyStatus
from ..models.ticket_category import check_ticket_category
from ..models.ticket_category import TicketCategory
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metadata import Metadata





T = TypeVar("T", bound="PatchTicketBody")



@_attrs_define
class PatchTicketBody:
    """ `status`, or any of `externalRef`, `metadata`, `partner`, `priority`, `category` and `department` alone to change
    only those.

        Attributes:
            status (PatchTicketBodyStatus | Unset): Required unless the request sends `externalRef`, `metadata`, `partner`,
                `priority`, `category` or `department`.
            external_ref (None | str | Unset): Your own reference for this object, such as your customer or job id. It saves
                you keeping a map from our ids to yours. It can be up to 64 letters, digits, `_`, `.` or `-`. It is unique on
                your account for each kind of object. Two trunks cannot share one, but a trunk and a ticket can, and so can a
                trunk and a VPN user. Trunks, residential lines, Teams Direct Routing services and Voice API applications count
                as one kind, so a trunk and a line cannot share one either. A port in takes one too, kept for the port. The
                list's `externalRef` filter matches it exactly. Set it on create or with PATCH, on create only for a port in, or
                on an SMS sender request when you ask for the sender. Send null to clear it. Null when none is set. Example:
                CUST-1042.
            metadata (Metadata | None | Unset): Your own key-value pairs, as `Metadata` describes them. The map you send
                replaces the one we hold. `{}` or null clears it.
            complaint_outcome (PatchTicketBodyComplaintOutcome | Unset): The outcome recorded when resolving a complaint.
                The default is `resolved`. It is ignored for other tickets.
            resolved_at_first_contact (bool | None | Unset): Whether an end user's enquiry with no reply on it was resolved
                at first contact. It is ignored for other tickets.
            first_contact_reason (FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 |
                None | Unset): Why an end user's enquiry was not resolved at first contact. `more_information`: you needed more
                from them. `investigation`: it took time to investigate. `another_party`: another team or a supplier was needed.
                `answer_did_not_resolve`: the first answer didn't resolve it. `new_question`: they asked something else. Null
                when none is recorded. Example: more_information.
            comment (str | Unset): A public reply posted with the status change.
            partner (None | str | Unset): The partner to record the ticket for, by the id `GET /partners` gives. Null
                records it for none. Example: 3f2b8c1e-6d47-4b0a-9a51-7c2e5d8f9b10.
            priority (PatchTicketBodyPriority | Unset): The new priority of your end user's own ticket.
            category (TicketCategory | Unset): The ticket's category. It says what kind of work the ticket is. We use it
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
            department (str | Unset): The department to move your end user's own ticket to, by its name in the portal, under
                Support Tickets, then Departments. It must be one of yours. Example: Accounts.
     """

    status: PatchTicketBodyStatus | Unset = UNSET
    external_ref: None | str | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET
    complaint_outcome: PatchTicketBodyComplaintOutcome | Unset = UNSET
    resolved_at_first_contact: bool | None | Unset = UNSET
    first_contact_reason: FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 | None | Unset = UNSET
    comment: str | Unset = UNSET
    partner: None | str | Unset = UNSET
    priority: PatchTicketBodyPriority | Unset = UNSET
    category: TicketCategory | Unset = UNSET
    department: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata import Metadata # noqa: PLC0415
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        external_ref: None | str | Unset
        if isinstance(self.external_ref, Unset):
            external_ref = UNSET
        else:
            external_ref = self.external_ref

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        complaint_outcome: str | Unset = UNSET
        if not isinstance(self.complaint_outcome, Unset):
            complaint_outcome = self.complaint_outcome


        resolved_at_first_contact: bool | None | Unset
        if isinstance(self.resolved_at_first_contact, Unset):
            resolved_at_first_contact = UNSET
        else:
            resolved_at_first_contact = self.resolved_at_first_contact

        first_contact_reason: None | str | Unset
        if isinstance(self.first_contact_reason, Unset):
            first_contact_reason = UNSET
        elif isinstance(self.first_contact_reason, str):
            first_contact_reason = self.first_contact_reason
        elif isinstance(self.first_contact_reason, str):
            first_contact_reason = self.first_contact_reason
        elif isinstance(self.first_contact_reason, str):
            first_contact_reason = self.first_contact_reason
        else:
            first_contact_reason = self.first_contact_reason

        comment = self.comment

        partner: None | str | Unset
        if isinstance(self.partner, Unset):
            partner = UNSET
        else:
            partner = self.partner

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority


        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category


        department = self.department


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if external_ref is not UNSET:
            field_dict["externalRef"] = external_ref
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if complaint_outcome is not UNSET:
            field_dict["complaintOutcome"] = complaint_outcome
        if resolved_at_first_contact is not UNSET:
            field_dict["resolvedAtFirstContact"] = resolved_at_first_contact
        if first_contact_reason is not UNSET:
            field_dict["firstContactReason"] = first_contact_reason
        if comment is not UNSET:
            field_dict["comment"] = comment
        if partner is not UNSET:
            field_dict["partner"] = partner
        if priority is not UNSET:
            field_dict["priority"] = priority
        if category is not UNSET:
            field_dict["category"] = category
        if department is not UNSET:
            field_dict["department"] = department

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata import Metadata # noqa: PLC0415
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: PatchTicketBodyStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_patch_ticket_body_status(_status)




        def _parse_external_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_ref = _parse_external_ref(d.pop("externalRef", UNSET))


        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_metadata_input_type_0 = Metadata.from_dict(data)



                return componentsschemas_metadata_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))


        _complaint_outcome = d.pop("complaintOutcome", UNSET)
        complaint_outcome: PatchTicketBodyComplaintOutcome | Unset
        if isinstance(_complaint_outcome,  Unset):
            complaint_outcome = UNSET
        else:
            complaint_outcome = check_patch_ticket_body_complaint_outcome(_complaint_outcome)




        def _parse_resolved_at_first_contact(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        resolved_at_first_contact = _parse_resolved_at_first_contact(d.pop("resolvedAtFirstContact", UNSET))


        def _parse_first_contact_reason(data: object) -> FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_first_contact_reason_type_1 = check_first_contact_reason_type_1(data)



                return componentsschemas_first_contact_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_first_contact_reason_type_2_type_1 = check_first_contact_reason_type_2_type_1(data)



                return componentsschemas_first_contact_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_first_contact_reason_type_3_type_1 = check_first_contact_reason_type_3_type_1(data)



                return componentsschemas_first_contact_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FirstContactReasonType1 | FirstContactReasonType2Type1 | FirstContactReasonType3Type1 | None | Unset, data)

        first_contact_reason = _parse_first_contact_reason(d.pop("firstContactReason", UNSET))


        comment = d.pop("comment", UNSET)

        def _parse_partner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner = _parse_partner(d.pop("partner", UNSET))


        _priority = d.pop("priority", UNSET)
        priority: PatchTicketBodyPriority | Unset
        if isinstance(_priority,  Unset):
            priority = UNSET
        else:
            priority = check_patch_ticket_body_priority(_priority)




        _category = d.pop("category", UNSET)
        category: TicketCategory | Unset
        if isinstance(_category,  Unset):
            category = UNSET
        else:
            category = check_ticket_category(_category)




        department = d.pop("department", UNSET)

        patch_ticket_body = cls(
            status=status,
            external_ref=external_ref,
            metadata=metadata,
            complaint_outcome=complaint_outcome,
            resolved_at_first_contact=resolved_at_first_contact,
            first_contact_reason=first_contact_reason,
            comment=comment,
            partner=partner,
            priority=priority,
            category=category,
            department=department,
        )


        patch_ticket_body.additional_properties = d
        return patch_ticket_body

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
