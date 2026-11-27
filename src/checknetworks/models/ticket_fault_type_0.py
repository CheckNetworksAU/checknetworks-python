from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.ticket_fault_type_0_service_kind import check_ticket_fault_type_0_service_kind
from ..models.ticket_fault_type_0_service_kind import TicketFaultType0ServiceKind
from ..models.ticket_fault_type_0_type import check_ticket_fault_type_0_type
from ..models.ticket_fault_type_0_type import TicketFaultType0Type
from typing import cast

if TYPE_CHECKING:
  from ..models.ticket_fault_checklist import TicketFaultChecklist
  from ..models.ticket_fault_site_contact_type_0 import TicketFaultSiteContactType0
  from ..models.ticket_fault_test_ref import TicketFaultTestRef





T = TypeVar("T", bound="TicketFaultType0")



@_attrs_define
class TicketFaultType0:
    """ A fault ticket's fields, as raised with `POST /tickets`. Null on a ticket that is not a fault ticket.

        Attributes:
            service_kind (TicketFaultType0ServiceKind): `data` for a data service, `voice` for a trunk or a number. It says
                which list `type` comes from.
            type_ (TicketFaultType0Type):
            symptoms (list[str]):
            test_refs (list[TicketFaultTestRef]): The tests and health checks of the service you linked.
            site_contact (None | TicketFaultSiteContactType0): Who to contact at the site, when one was given.
            access_notes (None | str):
            preferred_appointment (None | str):
            checklist (TicketFaultChecklist): The checklist answers given. A question left unanswered is absent.
            additional_contacts (list[str]): Email addresses copied on our emails about the ticket.
     """

    service_kind: TicketFaultType0ServiceKind
    type_: TicketFaultType0Type
    symptoms: list[str]
    test_refs: list[TicketFaultTestRef]
    site_contact: None | TicketFaultSiteContactType0
    access_notes: None | str
    preferred_appointment: None | str
    checklist: TicketFaultChecklist
    additional_contacts: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_fault_checklist import TicketFaultChecklist # noqa: PLC0415
        from ..models.ticket_fault_site_contact_type_0 import TicketFaultSiteContactType0 # noqa: PLC0415
        from ..models.ticket_fault_test_ref import TicketFaultTestRef # noqa: PLC0415
        service_kind: str = self.service_kind

        type_: str = self.type_

        symptoms = self.symptoms



        test_refs = []
        for test_refs_item_data in self.test_refs:
            test_refs_item = test_refs_item_data.to_dict()
            test_refs.append(test_refs_item)



        site_contact: dict[str, Any] | None
        if isinstance(self.site_contact, TicketFaultSiteContactType0):
            site_contact = self.site_contact.to_dict()
        else:
            site_contact = self.site_contact

        access_notes: None | str
        access_notes = self.access_notes

        preferred_appointment: None | str
        preferred_appointment = self.preferred_appointment

        checklist = self.checklist.to_dict()

        additional_contacts = self.additional_contacts




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "serviceKind": service_kind,
            "type": type_,
            "symptoms": symptoms,
            "testRefs": test_refs,
            "siteContact": site_contact,
            "accessNotes": access_notes,
            "preferredAppointment": preferred_appointment,
            "checklist": checklist,
            "additionalContacts": additional_contacts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_fault_checklist import TicketFaultChecklist # noqa: PLC0415
        from ..models.ticket_fault_site_contact_type_0 import TicketFaultSiteContactType0 # noqa: PLC0415
        from ..models.ticket_fault_test_ref import TicketFaultTestRef # noqa: PLC0415
        d = dict(src_dict)
        service_kind = check_ticket_fault_type_0_service_kind(d.pop("serviceKind"))




        type_ = check_ticket_fault_type_0_type(d.pop("type"))




        symptoms = cast(list[str], d.pop("symptoms"))


        test_refs = []
        _test_refs = d.pop("testRefs")
        for test_refs_item_data in (_test_refs):
            test_refs_item = TicketFaultTestRef.from_dict(test_refs_item_data)



            test_refs.append(test_refs_item)


        def _parse_site_contact(data: object) -> None | TicketFaultSiteContactType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_ticket_fault_site_contact_type_0 = TicketFaultSiteContactType0.from_dict(data)



                return componentsschemas_ticket_fault_site_contact_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketFaultSiteContactType0, data)

        site_contact = _parse_site_contact(d.pop("siteContact"))


        def _parse_access_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        access_notes = _parse_access_notes(d.pop("accessNotes"))


        def _parse_preferred_appointment(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        preferred_appointment = _parse_preferred_appointment(d.pop("preferredAppointment"))


        checklist = TicketFaultChecklist.from_dict(d.pop("checklist"))




        additional_contacts = cast(list[str], d.pop("additionalContacts"))


        ticket_fault_type_0 = cls(
            service_kind=service_kind,
            type_=type_,
            symptoms=symptoms,
            test_refs=test_refs,
            site_contact=site_contact,
            access_notes=access_notes,
            preferred_appointment=preferred_appointment,
            checklist=checklist,
            additional_contacts=additional_contacts,
        )


        ticket_fault_type_0.additional_properties = d
        return ticket_fault_type_0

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
