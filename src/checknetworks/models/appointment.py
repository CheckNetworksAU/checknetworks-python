from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.appointment_appointment_sla import AppointmentAppointmentSLA
from ..models.appointment_appointment_sla import check_appointment_appointment_sla
from ..models.appointment_appointment_type import AppointmentAppointmentType
from ..models.appointment_appointment_type import check_appointment_appointment_type
from ..models.appointment_demand_type import AppointmentDemandType
from ..models.appointment_demand_type import check_appointment_demand_type
from ..models.appointment_end_user_type import AppointmentEndUserType
from ..models.appointment_end_user_type import check_appointment_end_user_type
from ..models.appointment_priority_assist import AppointmentPriorityAssist
from ..models.appointment_priority_assist import check_appointment_priority_assist
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.access_seeker_contact import AccessSeekerContact
  from ..models.appointment_history import AppointmentHistory
  from ..models.end_user_contact import EndUserContact
  from ..models.reason_code import ReasonCode
  from ..models.related_entity import RelatedEntity
  from ..models.site_access import SiteAccess
  from ..models.time_period import TimePeriod
  from ..models.time_slot import TimeSlot





T = TypeVar("T", bound="Appointment")



@_attrs_define
class Appointment:
    """ 
        Attributes:
            id (str | Unset): NBN Appointment ID
            href (str | Unset): Link to get appointment details from NBN
            external_id (str | Unset): RSP Reference ID provided in the request
            creation_date (datetime.datetime | Unset): Date the appointment record was created
            last_update (datetime.datetime | Unset): Date the appointment record was last updated
            status (str | Unset): The status of the appointment
            first_available_appointment (TimePeriod | Unset):
            reason_code (ReasonCode | Unset):
            priority_assist (AppointmentPriorityAssist | Unset): Priority Assistance required for appointment? Example: No.
            appointment_sla (AppointmentAppointmentSLA | Unset): SLA for the appointment. Example: Accelerated.
            appointment_type (AppointmentAppointmentType | Unset): Appointment Type Example: Appointment.
            end_user_type (AppointmentEndUserType | Unset): Type of End User Example: Business.
            demand_type (AppointmentDemandType | Unset): Value of Demand Type Example: Additional Install.
            site_access (SiteAccess | Unset):
            related_entity (list[RelatedEntity] | Unset):
            access_seeker_contact (AccessSeekerContact | Unset):
            end_user_contact (list[EndUserContact] | Unset):
            appointment_slot (TimeSlot | Unset):
            appointment_history (list[AppointmentHistory] | Unset): History of changes to the appointment slot
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    external_id: str | Unset = UNSET
    creation_date: datetime.datetime | Unset = UNSET
    last_update: datetime.datetime | Unset = UNSET
    status: str | Unset = UNSET
    first_available_appointment: TimePeriod | Unset = UNSET
    reason_code: ReasonCode | Unset = UNSET
    priority_assist: AppointmentPriorityAssist | Unset = UNSET
    appointment_sla: AppointmentAppointmentSLA | Unset = UNSET
    appointment_type: AppointmentAppointmentType | Unset = UNSET
    end_user_type: AppointmentEndUserType | Unset = UNSET
    demand_type: AppointmentDemandType | Unset = UNSET
    site_access: SiteAccess | Unset = UNSET
    related_entity: list[RelatedEntity] | Unset = UNSET
    access_seeker_contact: AccessSeekerContact | Unset = UNSET
    end_user_contact: list[EndUserContact] | Unset = UNSET
    appointment_slot: TimeSlot | Unset = UNSET
    appointment_history: list[AppointmentHistory] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.access_seeker_contact import AccessSeekerContact # noqa: PLC0415
        from ..models.appointment_history import AppointmentHistory # noqa: PLC0415
        from ..models.end_user_contact import EndUserContact # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_entity import RelatedEntity # noqa: PLC0415
        from ..models.site_access import SiteAccess # noqa: PLC0415
        from ..models.time_period import TimePeriod # noqa: PLC0415
        from ..models.time_slot import TimeSlot # noqa: PLC0415
        id = self.id

        href = self.href

        external_id = self.external_id

        creation_date: str | Unset = UNSET
        if not isinstance(self.creation_date, Unset):
            creation_date = self.creation_date.isoformat()

        last_update: str | Unset = UNSET
        if not isinstance(self.last_update, Unset):
            last_update = self.last_update.isoformat()

        status = self.status

        first_available_appointment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.first_available_appointment, Unset):
            first_available_appointment = self.first_available_appointment.to_dict()

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        priority_assist: str | Unset = UNSET
        if not isinstance(self.priority_assist, Unset):
            priority_assist = self.priority_assist


        appointment_sla: str | Unset = UNSET
        if not isinstance(self.appointment_sla, Unset):
            appointment_sla = self.appointment_sla


        appointment_type: str | Unset = UNSET
        if not isinstance(self.appointment_type, Unset):
            appointment_type = self.appointment_type


        end_user_type: str | Unset = UNSET
        if not isinstance(self.end_user_type, Unset):
            end_user_type = self.end_user_type


        demand_type: str | Unset = UNSET
        if not isinstance(self.demand_type, Unset):
            demand_type = self.demand_type


        site_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site_access, Unset):
            site_access = self.site_access.to_dict()

        related_entity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.related_entity, Unset):
            related_entity = []
            for related_entity_item_data in self.related_entity:
                related_entity_item = related_entity_item_data.to_dict()
                related_entity.append(related_entity_item)



        access_seeker_contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.access_seeker_contact, Unset):
            access_seeker_contact = self.access_seeker_contact.to_dict()

        end_user_contact: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.end_user_contact, Unset):
            end_user_contact = []
            for end_user_contact_item_data in self.end_user_contact:
                end_user_contact_item = end_user_contact_item_data.to_dict()
                end_user_contact.append(end_user_contact_item)



        appointment_slot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment_slot, Unset):
            appointment_slot = self.appointment_slot.to_dict()

        appointment_history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.appointment_history, Unset):
            appointment_history = []
            for appointment_history_item_data in self.appointment_history:
                appointment_history_item = appointment_history_item_data.to_dict()
                appointment_history.append(appointment_history_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if href is not UNSET:
            field_dict["href"] = href
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if creation_date is not UNSET:
            field_dict["creationDate"] = creation_date
        if last_update is not UNSET:
            field_dict["lastUpdate"] = last_update
        if status is not UNSET:
            field_dict["status"] = status
        if first_available_appointment is not UNSET:
            field_dict["firstAvailableAppointment"] = first_available_appointment
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if appointment_sla is not UNSET:
            field_dict["appointmentSLA"] = appointment_sla
        if appointment_type is not UNSET:
            field_dict["appointmentType"] = appointment_type
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if demand_type is not UNSET:
            field_dict["demandType"] = demand_type
        if site_access is not UNSET:
            field_dict["siteAccess"] = site_access
        if related_entity is not UNSET:
            field_dict["relatedEntity"] = related_entity
        if access_seeker_contact is not UNSET:
            field_dict["accessSeekerContact"] = access_seeker_contact
        if end_user_contact is not UNSET:
            field_dict["endUserContact"] = end_user_contact
        if appointment_slot is not UNSET:
            field_dict["appointmentSlot"] = appointment_slot
        if appointment_history is not UNSET:
            field_dict["appointmentHistory"] = appointment_history

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.access_seeker_contact import AccessSeekerContact # noqa: PLC0415
        from ..models.appointment_history import AppointmentHistory # noqa: PLC0415
        from ..models.end_user_contact import EndUserContact # noqa: PLC0415
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        from ..models.related_entity import RelatedEntity # noqa: PLC0415
        from ..models.site_access import SiteAccess # noqa: PLC0415
        from ..models.time_period import TimePeriod # noqa: PLC0415
        from ..models.time_slot import TimeSlot # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        href = d.pop("href", UNSET)

        external_id = d.pop("externalId", UNSET)

        _creation_date = d.pop("creationDate", UNSET)
        creation_date: datetime.datetime | Unset
        if isinstance(_creation_date,  Unset):
            creation_date = UNSET
        else:
            creation_date = datetime.datetime.fromisoformat(_creation_date)




        _last_update = d.pop("lastUpdate", UNSET)
        last_update: datetime.datetime | Unset
        if isinstance(_last_update,  Unset):
            last_update = UNSET
        else:
            last_update = datetime.datetime.fromisoformat(_last_update)




        status = d.pop("status", UNSET)

        _first_available_appointment = d.pop("firstAvailableAppointment", UNSET)
        first_available_appointment: TimePeriod | Unset
        if isinstance(_first_available_appointment,  Unset):
            first_available_appointment = UNSET
        else:
            first_available_appointment = TimePeriod.from_dict(_first_available_appointment)




        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: ReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = ReasonCode.from_dict(_reason_code)




        _priority_assist = d.pop("priorityAssist", UNSET)
        priority_assist: AppointmentPriorityAssist | Unset
        if isinstance(_priority_assist,  Unset):
            priority_assist = UNSET
        else:
            priority_assist = check_appointment_priority_assist(_priority_assist)




        _appointment_sla = d.pop("appointmentSLA", UNSET)
        appointment_sla: AppointmentAppointmentSLA | Unset
        if isinstance(_appointment_sla,  Unset):
            appointment_sla = UNSET
        else:
            appointment_sla = check_appointment_appointment_sla(_appointment_sla)




        _appointment_type = d.pop("appointmentType", UNSET)
        appointment_type: AppointmentAppointmentType | Unset
        if isinstance(_appointment_type,  Unset):
            appointment_type = UNSET
        else:
            appointment_type = check_appointment_appointment_type(_appointment_type)




        _end_user_type = d.pop("endUserType", UNSET)
        end_user_type: AppointmentEndUserType | Unset
        if isinstance(_end_user_type,  Unset):
            end_user_type = UNSET
        else:
            end_user_type = check_appointment_end_user_type(_end_user_type)




        _demand_type = d.pop("demandType", UNSET)
        demand_type: AppointmentDemandType | Unset
        if isinstance(_demand_type,  Unset):
            demand_type = UNSET
        else:
            demand_type = check_appointment_demand_type(_demand_type)




        _site_access = d.pop("siteAccess", UNSET)
        site_access: SiteAccess | Unset
        if isinstance(_site_access,  Unset):
            site_access = UNSET
        else:
            site_access = SiteAccess.from_dict(_site_access)




        _related_entity = d.pop("relatedEntity", UNSET)
        related_entity: list[RelatedEntity] | Unset = UNSET
        if _related_entity is not UNSET:
            related_entity = []
            for related_entity_item_data in _related_entity:
                related_entity_item = RelatedEntity.from_dict(related_entity_item_data)



                related_entity.append(related_entity_item)


        _access_seeker_contact = d.pop("accessSeekerContact", UNSET)
        access_seeker_contact: AccessSeekerContact | Unset
        if isinstance(_access_seeker_contact,  Unset):
            access_seeker_contact = UNSET
        else:
            access_seeker_contact = AccessSeekerContact.from_dict(_access_seeker_contact)




        _end_user_contact = d.pop("endUserContact", UNSET)
        end_user_contact: list[EndUserContact] | Unset = UNSET
        if _end_user_contact is not UNSET:
            end_user_contact = []
            for end_user_contact_item_data in _end_user_contact:
                end_user_contact_item = EndUserContact.from_dict(end_user_contact_item_data)



                end_user_contact.append(end_user_contact_item)


        _appointment_slot = d.pop("appointmentSlot", UNSET)
        appointment_slot: TimeSlot | Unset
        if isinstance(_appointment_slot,  Unset):
            appointment_slot = UNSET
        else:
            appointment_slot = TimeSlot.from_dict(_appointment_slot)




        _appointment_history = d.pop("appointmentHistory", UNSET)
        appointment_history: list[AppointmentHistory] | Unset = UNSET
        if _appointment_history is not UNSET:
            appointment_history = []
            for appointment_history_item_data in _appointment_history:
                appointment_history_item = AppointmentHistory.from_dict(appointment_history_item_data)



                appointment_history.append(appointment_history_item)


        appointment = cls(
            id=id,
            href=href,
            external_id=external_id,
            creation_date=creation_date,
            last_update=last_update,
            status=status,
            first_available_appointment=first_available_appointment,
            reason_code=reason_code,
            priority_assist=priority_assist,
            appointment_sla=appointment_sla,
            appointment_type=appointment_type,
            end_user_type=end_user_type,
            demand_type=demand_type,
            site_access=site_access,
            related_entity=related_entity,
            access_seeker_contact=access_seeker_contact,
            end_user_contact=end_user_contact,
            appointment_slot=appointment_slot,
            appointment_history=appointment_history,
        )


        appointment.additional_properties = d
        return appointment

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
