from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.patch_appointment_body_appointment_slot_type import check_patch_appointment_body_appointment_slot_type
from ..models.patch_appointment_body_appointment_slot_type import PatchAppointmentBodyAppointmentSlotType
from ..models.patch_appointment_body_end_user_contact_type import check_patch_appointment_body_end_user_contact_type
from ..models.patch_appointment_body_end_user_contact_type import PatchAppointmentBodyEndUserContactType
from ..models.patch_appointment_body_site_access_building_type import check_patch_appointment_body_site_access_building_type
from ..models.patch_appointment_body_site_access_building_type import PatchAppointmentBodySiteAccessBuildingType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PatchAppointmentBody")



@_attrs_define
class PatchAppointmentBody:
    """ 
        Attributes:
            end_user_contact_type (PatchAppointmentBodyEndUserContactType): End User, Type of Contact Person.
            end_user_contact_name (str): End User, Name of Contact Person.
            end_user_contact_phone (str): End User, Contact Phone Number.
            end_user_contact_email (str | Unset): (Optional) End User, Contact Email Address.
            end_user_contact_notes (str | Unset): (Optional) End User, Notes.
            site_access_conditions (str | Unset): (Optional) Site Access Details: Special conditions that nbn technicians
                will need to be aware of.
            site_access_notes (str | Unset): (Optional) Site Access Details: Any other information for the nbn technicians.
                Max length: 500
            site_access_instructions (str | Unset): (Optional) Site Access, Instructions for Site Access
            site_access_induction (str | Unset): (Optional) Site Access, Site Induction Requirements. Max length: 500
            site_access_considerations (str | Unset): (Optional) Site Access Details: Site Considerations.
                Any (comma separated) combination of "Heritage", "Environmental", "Cultural" and additional clarifying free
                text.
            site_access_building_name (str | Unset): (Optional) Site Access, Building Name. Max length: 100
            site_access_building_type (PatchAppointmentBodySiteAccessBuildingType | Unset): (Optional) Site Access, Building
                Type
            site_access_accreditation (str | Unset): (Optional) Site Access Details: Accreditation Requirements.
                Allowed values: ('None', 'Unknown', 'Current White Card', 'Elevated Work Platform Rescue', 'Industry Recognised
                CPR Training Course', 'nbn Safety And Awareness', 'Permit', 'Police Check Required', 'Power Awareness', 'Remove
                non friable Asbestos', 'Security Clearance', 'Site Induction Essential', 'Site Access Clearance', 'Supervised
                Asbestos Removal', 'Working At Heights', 'Working With Children', 'Other')
                If the value "Other" is selected, additional free text can be added to the string.  e.g., "Other Your Details
                Here".
                Max length: 500
            site_access_operational_hours (str | Unset): (Optional) Site Access, Operational hours of the site
            site_access_hazards (str | Unset): (Optional) Site Access Details: Information relating to any hazards nbn
                technicians will need to be aware of.
            appointment_slot_type (PatchAppointmentBodyAppointmentSlotType | Unset): (Conditional) Type of Appointment Time
                Slot.
                "AM" (morning), "PM" (afternoon), "AHA" (after hours), "CA" (customer appointment)
                After Hours Appointment (AHA) windows are:
                 • 5pm - 9pm (Monday to Friday)
                 • 8am - 12pm (Saturday & Sunday)
                 • 1pm - 5pm (Saturday & Sunday)
                AHA will apply to the following demand types:
                 • Standard Installation
                 • Non-Standard Installation
            start_date_time (datetime.datetime | Unset): (Conditional) Set the start time of a new timeslot
                Must be a future time, but only up to 90 days.
                Use /appointments/query/reschedule to find available slots.
                Example: "2020-07-27T06:52:52+10:00"
            end_date_time (datetime.datetime | Unset): (Optional) Set the end time of a new timeslot.
                Must be a future time but only up to 90 days, and must be after the `startDateTime`.
                Use /appointments/query/reschedule to find available slots.
                Example: "2020-07-27T06:52:52+10:00"
     """

    end_user_contact_type: PatchAppointmentBodyEndUserContactType
    end_user_contact_name: str
    end_user_contact_phone: str
    end_user_contact_email: str | Unset = UNSET
    end_user_contact_notes: str | Unset = UNSET
    site_access_conditions: str | Unset = UNSET
    site_access_notes: str | Unset = UNSET
    site_access_instructions: str | Unset = UNSET
    site_access_induction: str | Unset = UNSET
    site_access_considerations: str | Unset = UNSET
    site_access_building_name: str | Unset = UNSET
    site_access_building_type: PatchAppointmentBodySiteAccessBuildingType | Unset = UNSET
    site_access_accreditation: str | Unset = UNSET
    site_access_operational_hours: str | Unset = UNSET
    site_access_hazards: str | Unset = UNSET
    appointment_slot_type: PatchAppointmentBodyAppointmentSlotType | Unset = UNSET
    start_date_time: datetime.datetime | Unset = UNSET
    end_date_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        end_user_contact_type: str = self.end_user_contact_type

        end_user_contact_name = self.end_user_contact_name

        end_user_contact_phone = self.end_user_contact_phone

        end_user_contact_email = self.end_user_contact_email

        end_user_contact_notes = self.end_user_contact_notes

        site_access_conditions = self.site_access_conditions

        site_access_notes = self.site_access_notes

        site_access_instructions = self.site_access_instructions

        site_access_induction = self.site_access_induction

        site_access_considerations = self.site_access_considerations

        site_access_building_name = self.site_access_building_name

        site_access_building_type: str | Unset = UNSET
        if not isinstance(self.site_access_building_type, Unset):
            site_access_building_type = self.site_access_building_type


        site_access_accreditation = self.site_access_accreditation

        site_access_operational_hours = self.site_access_operational_hours

        site_access_hazards = self.site_access_hazards

        appointment_slot_type: str | Unset = UNSET
        if not isinstance(self.appointment_slot_type, Unset):
            appointment_slot_type = self.appointment_slot_type


        start_date_time: str | Unset = UNSET
        if not isinstance(self.start_date_time, Unset):
            start_date_time = self.start_date_time.isoformat()

        end_date_time: str | Unset = UNSET
        if not isinstance(self.end_date_time, Unset):
            end_date_time = self.end_date_time.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "endUserContactType": end_user_contact_type,
            "endUserContactName": end_user_contact_name,
            "endUserContactPhone": end_user_contact_phone,
        })
        if end_user_contact_email is not UNSET:
            field_dict["endUserContactEmail"] = end_user_contact_email
        if end_user_contact_notes is not UNSET:
            field_dict["endUserContactNotes"] = end_user_contact_notes
        if site_access_conditions is not UNSET:
            field_dict["siteAccessConditions"] = site_access_conditions
        if site_access_notes is not UNSET:
            field_dict["siteAccessNotes"] = site_access_notes
        if site_access_instructions is not UNSET:
            field_dict["siteAccessInstructions"] = site_access_instructions
        if site_access_induction is not UNSET:
            field_dict["siteAccessInduction"] = site_access_induction
        if site_access_considerations is not UNSET:
            field_dict["siteAccessConsiderations"] = site_access_considerations
        if site_access_building_name is not UNSET:
            field_dict["siteAccessBuildingName"] = site_access_building_name
        if site_access_building_type is not UNSET:
            field_dict["siteAccessBuildingType"] = site_access_building_type
        if site_access_accreditation is not UNSET:
            field_dict["siteAccessAccreditation"] = site_access_accreditation
        if site_access_operational_hours is not UNSET:
            field_dict["siteAccessOperationalHours"] = site_access_operational_hours
        if site_access_hazards is not UNSET:
            field_dict["siteAccessHazards"] = site_access_hazards
        if appointment_slot_type is not UNSET:
            field_dict["appointmentSlotType"] = appointment_slot_type
        if start_date_time is not UNSET:
            field_dict["startDateTime"] = start_date_time
        if end_date_time is not UNSET:
            field_dict["endDateTime"] = end_date_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        end_user_contact_type = check_patch_appointment_body_end_user_contact_type(d.pop("endUserContactType"))




        end_user_contact_name = d.pop("endUserContactName")

        end_user_contact_phone = d.pop("endUserContactPhone")

        end_user_contact_email = d.pop("endUserContactEmail", UNSET)

        end_user_contact_notes = d.pop("endUserContactNotes", UNSET)

        site_access_conditions = d.pop("siteAccessConditions", UNSET)

        site_access_notes = d.pop("siteAccessNotes", UNSET)

        site_access_instructions = d.pop("siteAccessInstructions", UNSET)

        site_access_induction = d.pop("siteAccessInduction", UNSET)

        site_access_considerations = d.pop("siteAccessConsiderations", UNSET)

        site_access_building_name = d.pop("siteAccessBuildingName", UNSET)

        _site_access_building_type = d.pop("siteAccessBuildingType", UNSET)
        site_access_building_type: PatchAppointmentBodySiteAccessBuildingType | Unset
        if isinstance(_site_access_building_type,  Unset):
            site_access_building_type = UNSET
        else:
            site_access_building_type = check_patch_appointment_body_site_access_building_type(_site_access_building_type)




        site_access_accreditation = d.pop("siteAccessAccreditation", UNSET)

        site_access_operational_hours = d.pop("siteAccessOperationalHours", UNSET)

        site_access_hazards = d.pop("siteAccessHazards", UNSET)

        _appointment_slot_type = d.pop("appointmentSlotType", UNSET)
        appointment_slot_type: PatchAppointmentBodyAppointmentSlotType | Unset
        if isinstance(_appointment_slot_type,  Unset):
            appointment_slot_type = UNSET
        else:
            appointment_slot_type = check_patch_appointment_body_appointment_slot_type(_appointment_slot_type)




        _start_date_time = d.pop("startDateTime", UNSET)
        start_date_time: datetime.datetime | Unset
        if isinstance(_start_date_time,  Unset):
            start_date_time = UNSET
        else:
            start_date_time = datetime.datetime.fromisoformat(_start_date_time)




        _end_date_time = d.pop("endDateTime", UNSET)
        end_date_time: datetime.datetime | Unset
        if isinstance(_end_date_time,  Unset):
            end_date_time = UNSET
        else:
            end_date_time = datetime.datetime.fromisoformat(_end_date_time)




        patch_appointment_body = cls(
            end_user_contact_type=end_user_contact_type,
            end_user_contact_name=end_user_contact_name,
            end_user_contact_phone=end_user_contact_phone,
            end_user_contact_email=end_user_contact_email,
            end_user_contact_notes=end_user_contact_notes,
            site_access_conditions=site_access_conditions,
            site_access_notes=site_access_notes,
            site_access_instructions=site_access_instructions,
            site_access_induction=site_access_induction,
            site_access_considerations=site_access_considerations,
            site_access_building_name=site_access_building_name,
            site_access_building_type=site_access_building_type,
            site_access_accreditation=site_access_accreditation,
            site_access_operational_hours=site_access_operational_hours,
            site_access_hazards=site_access_hazards,
            appointment_slot_type=appointment_slot_type,
            start_date_time=start_date_time,
            end_date_time=end_date_time,
        )


        patch_appointment_body.additional_properties = d
        return patch_appointment_body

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
