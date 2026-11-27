from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_create_request_fault_type_0_type import check_ticket_create_request_fault_type_0_type
from ..models.ticket_create_request_fault_type_0_type import TicketCreateRequestFaultType0Type
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.ticket_create_request_fault_type_0_site_contact_type_0 import TicketCreateRequestFaultType0SiteContactType0
  from ..models.ticket_fault_checklist import TicketFaultChecklist





T = TypeVar("T", bound="TicketCreateRequestFaultType0")



@_attrs_define
class TicketCreateRequestFaultType0:
    """ The fault, on a `technical` ticket about a data service, trunk or number. It is required there, and refused on any
    other ticket. There is no limit on open fault tickets for one service unless we set one. A service at the limit is
    refused with `fault_ticket_limit`. Add to the open ticket instead.

        Attributes:
            type_ (TicketCreateRequestFaultType0Type): For a data service, one of `speed`, `dropouts`, `noConnection`,
                `noService` or `other`. For a trunk or a number, one of `noDialTone`, `noCalls`, `callQuality`,
                `noInternational`, `nuisanceCalls`, `hardware` or `other`. Any other value is a 422 on `fault.type`.
            symptoms (list[str] | Unset):  Example: ['Drops every evening', 'Router shows no sync'].
            test_refs (list[str] | Unset): Tests and health checks you have run on this data service. Send a test's `id`
                from `POST /nbn/diagnostics`, or a health check's `hrId`. One that belongs to another service, or is unknown, is
                a 422 on `fault.testRefs.{n}`. A trunk or a number has none to link.
            site_contact (None | TicketCreateRequestFaultType0SiteContactType0 | Unset): Who our technician calls about
                access to the site.
            access_notes (None | str | Unset):  Example: Side gate, dog on site..
            preferred_appointment (None | str | Unset): When suits the site for a technician, in your words. Example:
                Tuesday morning.
            checklist (TicketFaultChecklist | Unset): The checklist answers given. A question left unanswered is absent.
            additional_contacts (list[str] | Unset): Email addresses to copy on our emails about the ticket.
     """

    type_: TicketCreateRequestFaultType0Type
    symptoms: list[str] | Unset = UNSET
    test_refs: list[str] | Unset = UNSET
    site_contact: None | TicketCreateRequestFaultType0SiteContactType0 | Unset = UNSET
    access_notes: None | str | Unset = UNSET
    preferred_appointment: None | str | Unset = UNSET
    checklist: TicketFaultChecklist | Unset = UNSET
    additional_contacts: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_create_request_fault_type_0_site_contact_type_0 import TicketCreateRequestFaultType0SiteContactType0 # noqa: PLC0415
        from ..models.ticket_fault_checklist import TicketFaultChecklist # noqa: PLC0415
        type_: str = self.type_

        symptoms: list[str] | Unset = UNSET
        if not isinstance(self.symptoms, Unset):
            symptoms = self.symptoms



        test_refs: list[str] | Unset = UNSET
        if not isinstance(self.test_refs, Unset):
            test_refs = self.test_refs



        site_contact: dict[str, Any] | None | Unset
        if isinstance(self.site_contact, Unset):
            site_contact = UNSET
        elif isinstance(self.site_contact, TicketCreateRequestFaultType0SiteContactType0):
            site_contact = self.site_contact.to_dict()
        else:
            site_contact = self.site_contact

        access_notes: None | str | Unset
        if isinstance(self.access_notes, Unset):
            access_notes = UNSET
        else:
            access_notes = self.access_notes

        preferred_appointment: None | str | Unset
        if isinstance(self.preferred_appointment, Unset):
            preferred_appointment = UNSET
        else:
            preferred_appointment = self.preferred_appointment

        checklist: dict[str, Any] | Unset = UNSET
        if not isinstance(self.checklist, Unset):
            checklist = self.checklist.to_dict()

        additional_contacts: list[str] | Unset = UNSET
        if not isinstance(self.additional_contacts, Unset):
            additional_contacts = self.additional_contacts




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
        })
        if symptoms is not UNSET:
            field_dict["symptoms"] = symptoms
        if test_refs is not UNSET:
            field_dict["testRefs"] = test_refs
        if site_contact is not UNSET:
            field_dict["siteContact"] = site_contact
        if access_notes is not UNSET:
            field_dict["accessNotes"] = access_notes
        if preferred_appointment is not UNSET:
            field_dict["preferredAppointment"] = preferred_appointment
        if checklist is not UNSET:
            field_dict["checklist"] = checklist
        if additional_contacts is not UNSET:
            field_dict["additionalContacts"] = additional_contacts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_create_request_fault_type_0_site_contact_type_0 import TicketCreateRequestFaultType0SiteContactType0 # noqa: PLC0415
        from ..models.ticket_fault_checklist import TicketFaultChecklist # noqa: PLC0415
        d = dict(src_dict)
        type_ = check_ticket_create_request_fault_type_0_type(d.pop("type"))




        symptoms = cast(list[str], d.pop("symptoms", UNSET))


        test_refs = cast(list[str], d.pop("testRefs", UNSET))


        def _parse_site_contact(data: object) -> None | TicketCreateRequestFaultType0SiteContactType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                site_contact_type_0 = TicketCreateRequestFaultType0SiteContactType0.from_dict(data)



                return site_contact_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketCreateRequestFaultType0SiteContactType0 | Unset, data)

        site_contact = _parse_site_contact(d.pop("siteContact", UNSET))


        def _parse_access_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        access_notes = _parse_access_notes(d.pop("accessNotes", UNSET))


        def _parse_preferred_appointment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preferred_appointment = _parse_preferred_appointment(d.pop("preferredAppointment", UNSET))


        _checklist = d.pop("checklist", UNSET)
        checklist: TicketFaultChecklist | Unset
        if isinstance(_checklist,  Unset):
            checklist = UNSET
        else:
            checklist = TicketFaultChecklist.from_dict(_checklist)




        additional_contacts = cast(list[str], d.pop("additionalContacts", UNSET))


        ticket_create_request_fault_type_0 = cls(
            type_=type_,
            symptoms=symptoms,
            test_refs=test_refs,
            site_contact=site_contact,
            access_notes=access_notes,
            preferred_appointment=preferred_appointment,
            checklist=checklist,
            additional_contacts=additional_contacts,
        )


        ticket_create_request_fault_type_0.additional_properties = d
        return ticket_create_request_fault_type_0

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
