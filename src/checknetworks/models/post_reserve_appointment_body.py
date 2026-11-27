from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.post_reserve_appointment_body_alternative_technology import check_post_reserve_appointment_body_alternative_technology
from ..models.post_reserve_appointment_body_alternative_technology import PostReserveAppointmentBodyAlternativeTechnology
from ..models.post_reserve_appointment_body_appointment_sla import check_post_reserve_appointment_body_appointment_sla
from ..models.post_reserve_appointment_body_appointment_sla import PostReserveAppointmentBodyAppointmentSLA
from ..models.post_reserve_appointment_body_appointment_slot_type import check_post_reserve_appointment_body_appointment_slot_type
from ..models.post_reserve_appointment_body_appointment_slot_type import PostReserveAppointmentBodyAppointmentSlotType
from ..models.post_reserve_appointment_body_demand_type import check_post_reserve_appointment_body_demand_type
from ..models.post_reserve_appointment_body_demand_type import PostReserveAppointmentBodyDemandType
from ..models.post_reserve_appointment_body_end_user_contact_type import check_post_reserve_appointment_body_end_user_contact_type
from ..models.post_reserve_appointment_body_end_user_contact_type import PostReserveAppointmentBodyEndUserContactType
from ..models.post_reserve_appointment_body_end_user_type import check_post_reserve_appointment_body_end_user_type
from ..models.post_reserve_appointment_body_end_user_type import PostReserveAppointmentBodyEndUserType
from ..models.post_reserve_appointment_body_service_restoration_sla import check_post_reserve_appointment_body_service_restoration_sla
from ..models.post_reserve_appointment_body_service_restoration_sla import PostReserveAppointmentBodyServiceRestorationSLA
from ..models.post_reserve_appointment_body_site_access_building_type import check_post_reserve_appointment_body_site_access_building_type
from ..models.post_reserve_appointment_body_site_access_building_type import PostReserveAppointmentBodySiteAccessBuildingType
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PostReserveAppointmentBody")



@_attrs_define
class PostReserveAppointmentBody:
    """ 
        Attributes:
            loc_id (str): NBN Location ID of the premises that this appointment is for.
            demand_type (PostReserveAppointmentBodyDemandType): The Demand Type of the appointment.
                 - "Standard Install" - for most Activation appointments
                 - "Non EU Jumper Only" - for NCAS SC12 Active lines where `installOptionCentralSplitter` = "false"
                 - "Additional Install" - for installing Central Splitter at connected premises
                 - "Service Restoration" - for restoring an affected active service
                 - "Install - Deinstall" - for combined installation and de-installation work at the premises
                 - "Non Standard Install" - for installations requiring non-standard work
            end_user_contact_type (PostReserveAppointmentBodyEndUserContactType): End User, Type of Contact Person.
            end_user_contact_name (str): End User, Name of Contact Person.
            end_user_contact_phone (str): End User, Contact Phone Number.
            service_restoration_sla (PostReserveAppointmentBodyServiceRestorationSLA | Unset): (Conditional) Product
                Instance Service Restoration SLA.
                Do not specify for Activation appointments for new Orders.
            appointment_slot_type (PostReserveAppointmentBodyAppointmentSlotType | Unset): (Conditional) Type of Appointment
                Time Slot.
                This value will be auto-detected for standard 'AM' or 'PM' timeslots, but this field must be specified for 'AHA'
                and 'CA' timeslots.
                It is recommended to always set this value.
                'AM' (morning), 'PM' (afternoon), 'AHA' (after hours), 'CA' (customer appointment)
                After Hours Appointment (AHA) windows are:
                 • 5pm - 9pm (Monday to Friday)
                 • 8am - 12pm (Saturday & Sunday)
                 • 1pm - 5pm (Saturday & Sunday)
                AHA will apply to the following demand types:
                 • Standard Installation
                 • Non-Standard Installation
            appointment_sla (PostReserveAppointmentBodyAppointmentSLA | Unset): (Conditional) The Appointment Service Level
                Agreement (SLA).
                Field is required for Demand Type "Standard Install".
                Do not specify for Demand Type "Service Restoration".
            start_date_time (datetime.datetime | Unset): (Conditional) Set the start time of a new timeslot. Must be a
                future time, but only up to 90 days.
                Use /appointments/query/new to find available slots.
                Example: "2020-07-27T06:52:52+10:00"
            end_date_time (datetime.datetime | Unset): (Optional) Set the end time of a new timeslot. Must be a future time
                but only up to 90 days, and must be after the `startDateTime`.
                Use /appointments/query/new to find available slots.
                Example: "2020-07-27T06:52:52+10:00"
            within_time_window (bool | Unset): (Conditional) Appointment Slot, Within the Time Window.
            end_user_type (PostReserveAppointmentBodyEndUserType | Unset): (Optional) Type of End-User
            end_user_contact_email (str | Unset): (Optional) End User, Contact Email Address.
            end_user_contact_notes (str | Unset): (Optional) End User, Notes.
            site_access_building_name (str | Unset): (Optional) Site Access Details: Building Name.
                Max length: 100
            site_access_building_type (PostReserveAppointmentBodySiteAccessBuildingType | Unset): (Optional) Site Access
                Details: Building Type.
            site_access_instructions (str | Unset): (Optional) Site Access Details: Access Instructions.
                Max length: 500
            site_access_induction (str | Unset): (Conditional) Site Access Details: Induction Requirements.
                Mandatory if End User Type is "Business". Max length: 500
            site_access_accreditation (str | Unset): (Conditional) Site Access Details: Accreditation Requirements.
                Mandatory if End User Type is "Business".
                Allowed values: ('None', 'Unknown', 'Current White Card', 'Elevated Work Platform Rescue', 'Industry Recognised
                CPR Training Course', 'nbn Safety And Awareness', 'Permit', 'Police Check Required', 'Power Awareness', 'Remove
                non friable Asbestos', 'Security Clearance', 'Site Induction Essential', 'Site Access Clearance', 'Supervised
                Asbestos Removal', 'Working At Heights', 'Working With Children', 'Other')
                If the value "Other" is selected, additional free text can be added to the string.  e.g., "Other Your Details
                Here".
                Max length: 500
            site_access_considerations (str | Unset): (Optional) Site Access Details: Site Considerations.
                Any (comma separated) combination of "Heritage", "Environmental", "Cultural" and additional clarifying free
                text.
            site_access_operational_hours (str | Unset): (Conditional) Site Access Details: Operational hours of the site.
                Mandatory if End User Type is "Business"
            site_access_hazards (str | Unset): (Optional) Site Access Details: Information relating to any hazards nbn
                technicians will need to be aware of.
            site_access_conditions (str | Unset): (Optional) Site Access Details: Special conditions that nbn technicians
                will need to be aware of.
            site_access_notes (str | Unset): (Optional) Site Access Details: Any other information for the nbn technicians.
                Max length: 500
            related_order_id (str | Unset): (Optional) Related Entities, NBN Product Order ID
                This will relate a Product Order to this Appointment record.
                IMPORTANT! This will not attach the Appointment to a related Connect Order. You must call the
                `/orders/add_appointment` API with the resulting APT # to attach to an order.
            related_product (str | Unset): (Optional) Related Entities, NBN Product ID
            copper_pair_id (str | Unset): (Optional) Related Entities, NBN Copper Pair ID
            priority_assist (bool | Unset): (Optional) Priority Assist required or not.
                Priority timeslots will only be returned if "true" and the Appointment SLA value is "Standard".
                Only specify "true" where the end user is eligible for a Downstream Priority Assistance Service in accordance
                with NBN Co's Wholesale Broadband Agreement.
                "true" is accepted only for a customer on our Priority Assistance register (the end user named in `endUser`, or
                when none is named the account or your own end user); otherwise the reservation is refused with a 422 on
                `priorityAssist` before the carrier is asked. Default: False.
            end_user (str | Unset): (Optional) Ours, not the carrier's: the number of the end user the appointment is for,
                as `POST /data/orders` takes it. With `priorityAssist` true it is that end user's registration that counts; an
                end user that is not this account's is refused with a 422 on `priorityAssist`. Left out, the account's own
                registration counts, or the one on your own end user (made when you register yourself); another end user's
                counts only when named.
            trouble_ticket_id (str | Unset): (Optional) ID of an NBN Trouble Ticket relevant to this appointment.
                e.g., "INC190100002402"
            incident_id (str | Unset): (Optional) ID of an NBN Incident report
            alternative_technology (PostReserveAppointmentBodyAlternativeTechnology | Unset): (Conditional) For FTTN/C Fibre
                Uplift appointments only.
                Specify as "Fibre" if uplifting a FTTN or FTTC location to Fibre.
     """

    loc_id: str
    demand_type: PostReserveAppointmentBodyDemandType
    end_user_contact_type: PostReserveAppointmentBodyEndUserContactType
    end_user_contact_name: str
    end_user_contact_phone: str
    service_restoration_sla: PostReserveAppointmentBodyServiceRestorationSLA | Unset = UNSET
    appointment_slot_type: PostReserveAppointmentBodyAppointmentSlotType | Unset = UNSET
    appointment_sla: PostReserveAppointmentBodyAppointmentSLA | Unset = UNSET
    start_date_time: datetime.datetime | Unset = UNSET
    end_date_time: datetime.datetime | Unset = UNSET
    within_time_window: bool | Unset = UNSET
    end_user_type: PostReserveAppointmentBodyEndUserType | Unset = UNSET
    end_user_contact_email: str | Unset = UNSET
    end_user_contact_notes: str | Unset = UNSET
    site_access_building_name: str | Unset = UNSET
    site_access_building_type: PostReserveAppointmentBodySiteAccessBuildingType | Unset = UNSET
    site_access_instructions: str | Unset = UNSET
    site_access_induction: str | Unset = UNSET
    site_access_accreditation: str | Unset = UNSET
    site_access_considerations: str | Unset = UNSET
    site_access_operational_hours: str | Unset = UNSET
    site_access_hazards: str | Unset = UNSET
    site_access_conditions: str | Unset = UNSET
    site_access_notes: str | Unset = UNSET
    related_order_id: str | Unset = UNSET
    related_product: str | Unset = UNSET
    copper_pair_id: str | Unset = UNSET
    priority_assist: bool | Unset = False
    end_user: str | Unset = UNSET
    trouble_ticket_id: str | Unset = UNSET
    incident_id: str | Unset = UNSET
    alternative_technology: PostReserveAppointmentBodyAlternativeTechnology | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        loc_id = self.loc_id

        demand_type: str = self.demand_type

        end_user_contact_type: str = self.end_user_contact_type

        end_user_contact_name = self.end_user_contact_name

        end_user_contact_phone = self.end_user_contact_phone

        service_restoration_sla: str | Unset = UNSET
        if not isinstance(self.service_restoration_sla, Unset):
            service_restoration_sla = self.service_restoration_sla


        appointment_slot_type: str | Unset = UNSET
        if not isinstance(self.appointment_slot_type, Unset):
            appointment_slot_type = self.appointment_slot_type


        appointment_sla: str | Unset = UNSET
        if not isinstance(self.appointment_sla, Unset):
            appointment_sla = self.appointment_sla


        start_date_time: str | Unset = UNSET
        if not isinstance(self.start_date_time, Unset):
            start_date_time = self.start_date_time.isoformat()

        end_date_time: str | Unset = UNSET
        if not isinstance(self.end_date_time, Unset):
            end_date_time = self.end_date_time.isoformat()

        within_time_window = self.within_time_window

        end_user_type: str | Unset = UNSET
        if not isinstance(self.end_user_type, Unset):
            end_user_type = self.end_user_type


        end_user_contact_email = self.end_user_contact_email

        end_user_contact_notes = self.end_user_contact_notes

        site_access_building_name = self.site_access_building_name

        site_access_building_type: str | Unset = UNSET
        if not isinstance(self.site_access_building_type, Unset):
            site_access_building_type = self.site_access_building_type


        site_access_instructions = self.site_access_instructions

        site_access_induction = self.site_access_induction

        site_access_accreditation = self.site_access_accreditation

        site_access_considerations = self.site_access_considerations

        site_access_operational_hours = self.site_access_operational_hours

        site_access_hazards = self.site_access_hazards

        site_access_conditions = self.site_access_conditions

        site_access_notes = self.site_access_notes

        related_order_id = self.related_order_id

        related_product = self.related_product

        copper_pair_id = self.copper_pair_id

        priority_assist = self.priority_assist

        end_user = self.end_user

        trouble_ticket_id = self.trouble_ticket_id

        incident_id = self.incident_id

        alternative_technology: str | Unset = UNSET
        if not isinstance(self.alternative_technology, Unset):
            alternative_technology = self.alternative_technology



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "locId": loc_id,
            "demandType": demand_type,
            "endUserContactType": end_user_contact_type,
            "endUserContactName": end_user_contact_name,
            "endUserContactPhone": end_user_contact_phone,
        })
        if service_restoration_sla is not UNSET:
            field_dict["serviceRestorationSLA"] = service_restoration_sla
        if appointment_slot_type is not UNSET:
            field_dict["appointmentSlotType"] = appointment_slot_type
        if appointment_sla is not UNSET:
            field_dict["appointmentSLA"] = appointment_sla
        if start_date_time is not UNSET:
            field_dict["startDateTime"] = start_date_time
        if end_date_time is not UNSET:
            field_dict["endDateTime"] = end_date_time
        if within_time_window is not UNSET:
            field_dict["withinTimeWindow"] = within_time_window
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if end_user_contact_email is not UNSET:
            field_dict["endUserContactEmail"] = end_user_contact_email
        if end_user_contact_notes is not UNSET:
            field_dict["endUserContactNotes"] = end_user_contact_notes
        if site_access_building_name is not UNSET:
            field_dict["siteAccessBuildingName"] = site_access_building_name
        if site_access_building_type is not UNSET:
            field_dict["siteAccessBuildingType"] = site_access_building_type
        if site_access_instructions is not UNSET:
            field_dict["siteAccessInstructions"] = site_access_instructions
        if site_access_induction is not UNSET:
            field_dict["siteAccessInduction"] = site_access_induction
        if site_access_accreditation is not UNSET:
            field_dict["siteAccessAccreditation"] = site_access_accreditation
        if site_access_considerations is not UNSET:
            field_dict["siteAccessConsiderations"] = site_access_considerations
        if site_access_operational_hours is not UNSET:
            field_dict["siteAccessOperationalHours"] = site_access_operational_hours
        if site_access_hazards is not UNSET:
            field_dict["siteAccessHazards"] = site_access_hazards
        if site_access_conditions is not UNSET:
            field_dict["siteAccessConditions"] = site_access_conditions
        if site_access_notes is not UNSET:
            field_dict["siteAccessNotes"] = site_access_notes
        if related_order_id is not UNSET:
            field_dict["relatedOrderId"] = related_order_id
        if related_product is not UNSET:
            field_dict["relatedProduct"] = related_product
        if copper_pair_id is not UNSET:
            field_dict["copperPairId"] = copper_pair_id
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if end_user is not UNSET:
            field_dict["endUser"] = end_user
        if trouble_ticket_id is not UNSET:
            field_dict["troubleTicketId"] = trouble_ticket_id
        if incident_id is not UNSET:
            field_dict["incidentId"] = incident_id
        if alternative_technology is not UNSET:
            field_dict["alternativeTechnology"] = alternative_technology

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        loc_id = d.pop("locId")

        demand_type = check_post_reserve_appointment_body_demand_type(d.pop("demandType"))




        end_user_contact_type = check_post_reserve_appointment_body_end_user_contact_type(d.pop("endUserContactType"))




        end_user_contact_name = d.pop("endUserContactName")

        end_user_contact_phone = d.pop("endUserContactPhone")

        _service_restoration_sla = d.pop("serviceRestorationSLA", UNSET)
        service_restoration_sla: PostReserveAppointmentBodyServiceRestorationSLA | Unset
        if isinstance(_service_restoration_sla,  Unset):
            service_restoration_sla = UNSET
        else:
            service_restoration_sla = check_post_reserve_appointment_body_service_restoration_sla(_service_restoration_sla)




        _appointment_slot_type = d.pop("appointmentSlotType", UNSET)
        appointment_slot_type: PostReserveAppointmentBodyAppointmentSlotType | Unset
        if isinstance(_appointment_slot_type,  Unset):
            appointment_slot_type = UNSET
        else:
            appointment_slot_type = check_post_reserve_appointment_body_appointment_slot_type(_appointment_slot_type)




        _appointment_sla = d.pop("appointmentSLA", UNSET)
        appointment_sla: PostReserveAppointmentBodyAppointmentSLA | Unset
        if isinstance(_appointment_sla,  Unset):
            appointment_sla = UNSET
        else:
            appointment_sla = check_post_reserve_appointment_body_appointment_sla(_appointment_sla)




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




        within_time_window = d.pop("withinTimeWindow", UNSET)

        _end_user_type = d.pop("endUserType", UNSET)
        end_user_type: PostReserveAppointmentBodyEndUserType | Unset
        if isinstance(_end_user_type,  Unset):
            end_user_type = UNSET
        else:
            end_user_type = check_post_reserve_appointment_body_end_user_type(_end_user_type)




        end_user_contact_email = d.pop("endUserContactEmail", UNSET)

        end_user_contact_notes = d.pop("endUserContactNotes", UNSET)

        site_access_building_name = d.pop("siteAccessBuildingName", UNSET)

        _site_access_building_type = d.pop("siteAccessBuildingType", UNSET)
        site_access_building_type: PostReserveAppointmentBodySiteAccessBuildingType | Unset
        if isinstance(_site_access_building_type,  Unset):
            site_access_building_type = UNSET
        else:
            site_access_building_type = check_post_reserve_appointment_body_site_access_building_type(_site_access_building_type)




        site_access_instructions = d.pop("siteAccessInstructions", UNSET)

        site_access_induction = d.pop("siteAccessInduction", UNSET)

        site_access_accreditation = d.pop("siteAccessAccreditation", UNSET)

        site_access_considerations = d.pop("siteAccessConsiderations", UNSET)

        site_access_operational_hours = d.pop("siteAccessOperationalHours", UNSET)

        site_access_hazards = d.pop("siteAccessHazards", UNSET)

        site_access_conditions = d.pop("siteAccessConditions", UNSET)

        site_access_notes = d.pop("siteAccessNotes", UNSET)

        related_order_id = d.pop("relatedOrderId", UNSET)

        related_product = d.pop("relatedProduct", UNSET)

        copper_pair_id = d.pop("copperPairId", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        end_user = d.pop("endUser", UNSET)

        trouble_ticket_id = d.pop("troubleTicketId", UNSET)

        incident_id = d.pop("incidentId", UNSET)

        _alternative_technology = d.pop("alternativeTechnology", UNSET)
        alternative_technology: PostReserveAppointmentBodyAlternativeTechnology | Unset
        if isinstance(_alternative_technology,  Unset):
            alternative_technology = UNSET
        else:
            alternative_technology = check_post_reserve_appointment_body_alternative_technology(_alternative_technology)




        post_reserve_appointment_body = cls(
            loc_id=loc_id,
            demand_type=demand_type,
            end_user_contact_type=end_user_contact_type,
            end_user_contact_name=end_user_contact_name,
            end_user_contact_phone=end_user_contact_phone,
            service_restoration_sla=service_restoration_sla,
            appointment_slot_type=appointment_slot_type,
            appointment_sla=appointment_sla,
            start_date_time=start_date_time,
            end_date_time=end_date_time,
            within_time_window=within_time_window,
            end_user_type=end_user_type,
            end_user_contact_email=end_user_contact_email,
            end_user_contact_notes=end_user_contact_notes,
            site_access_building_name=site_access_building_name,
            site_access_building_type=site_access_building_type,
            site_access_instructions=site_access_instructions,
            site_access_induction=site_access_induction,
            site_access_accreditation=site_access_accreditation,
            site_access_considerations=site_access_considerations,
            site_access_operational_hours=site_access_operational_hours,
            site_access_hazards=site_access_hazards,
            site_access_conditions=site_access_conditions,
            site_access_notes=site_access_notes,
            related_order_id=related_order_id,
            related_product=related_product,
            copper_pair_id=copper_pair_id,
            priority_assist=priority_assist,
            end_user=end_user,
            trouble_ticket_id=trouble_ticket_id,
            incident_id=incident_id,
            alternative_technology=alternative_technology,
        )


        post_reserve_appointment_body.additional_properties = d
        return post_reserve_appointment_body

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
