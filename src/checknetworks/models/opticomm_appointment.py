from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.opticomm_appointment_appointment_history_item import OpticommAppointmentAppointmentHistoryItem
  from ..models.opticomm_appointment_appointment_slot import OpticommAppointmentAppointmentSlot
  from ..models.opticomm_appointment_end_user_contact_item import OpticommAppointmentEndUserContactItem
  from ..models.opticomm_appointment_place import OpticommAppointmentPlace
  from ..models.opticomm_appointment_reason_code import OpticommAppointmentReasonCode
  from ..models.opticomm_appointment_site_access import OpticommAppointmentSiteAccess
  from ..models.opticomm_work_zone import OpticommWorkZone





T = TypeVar("T", bound="OpticommAppointment")



@_attrs_define
class OpticommAppointment:
    """ The carrier's own npis-appointments `Appointment` document — an integration built against Opticomm reads it
    unchanged. `externalId` carries YOUR reference for the appointment (supplied on create, renamed via PATCH); the
    carrier-side correlation key is Check Networks' own and never appears. `accessSeekerContact` is server-owned and
    omitted. Hrefs point at this API's own resources.

        Attributes:
            id (str | Unset): The carrier appointment id (OAT #). Example: OAT000000042611.
            href (str | Unset): This appointment on this API. Example:
                https://api.checknetworks.com/opticomm/appointments/OAT000000042611.
            external_id (str | Unset): Your reference for the appointment. Example: PO-2026-04821.
            creation_date (datetime.datetime | Unset):
            last_update (datetime.datetime | Unset):
            status (str | Unset): RESERVED | BOOKED | IN PROGRESS | COMPLETED | INCOMPLETE | CANCELLED, verbatim. Example:
                RESERVED.
            reason_code (OpticommAppointmentReasonCode | Unset):
            priority_assist (str | Unset):  Example: No.
            appointment_sla (str | Unset):  Example: Standard.
            end_user_type (str | Unset):  Example: Residential.
            demand_type (str | Unset):  Example: Standard Install.
            appointment_type (str | Unset):  Example: Appointment.
            planned_completion_date (datetime.datetime | Unset):
            end_user_contact (list[OpticommAppointmentEndUserContactItem] | Unset):
            appointment_slot (OpticommAppointmentAppointmentSlot | Unset):
            place (OpticommAppointmentPlace | Unset):
            site_access (OpticommAppointmentSiteAccess | Unset): The full upstream site-access block, as supplied.
            work_zone (OpticommWorkZone | Unset): The carrier's work-zone (community) context for a property, as upstream
                sends it.
            appointment_history (list[OpticommAppointmentAppointmentHistoryItem] | Unset):
     """

    id: str | Unset = UNSET
    href: str | Unset = UNSET
    external_id: str | Unset = UNSET
    creation_date: datetime.datetime | Unset = UNSET
    last_update: datetime.datetime | Unset = UNSET
    status: str | Unset = UNSET
    reason_code: OpticommAppointmentReasonCode | Unset = UNSET
    priority_assist: str | Unset = UNSET
    appointment_sla: str | Unset = UNSET
    end_user_type: str | Unset = UNSET
    demand_type: str | Unset = UNSET
    appointment_type: str | Unset = UNSET
    planned_completion_date: datetime.datetime | Unset = UNSET
    end_user_contact: list[OpticommAppointmentEndUserContactItem] | Unset = UNSET
    appointment_slot: OpticommAppointmentAppointmentSlot | Unset = UNSET
    place: OpticommAppointmentPlace | Unset = UNSET
    site_access: OpticommAppointmentSiteAccess | Unset = UNSET
    work_zone: OpticommWorkZone | Unset = UNSET
    appointment_history: list[OpticommAppointmentAppointmentHistoryItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.opticomm_appointment_appointment_history_item import OpticommAppointmentAppointmentHistoryItem # noqa: PLC0415
        from ..models.opticomm_appointment_appointment_slot import OpticommAppointmentAppointmentSlot # noqa: PLC0415
        from ..models.opticomm_appointment_end_user_contact_item import OpticommAppointmentEndUserContactItem # noqa: PLC0415
        from ..models.opticomm_appointment_place import OpticommAppointmentPlace # noqa: PLC0415
        from ..models.opticomm_appointment_reason_code import OpticommAppointmentReasonCode # noqa: PLC0415
        from ..models.opticomm_appointment_site_access import OpticommAppointmentSiteAccess # noqa: PLC0415
        from ..models.opticomm_work_zone import OpticommWorkZone # noqa: PLC0415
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

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        priority_assist = self.priority_assist

        appointment_sla = self.appointment_sla

        end_user_type = self.end_user_type

        demand_type = self.demand_type

        appointment_type = self.appointment_type

        planned_completion_date: str | Unset = UNSET
        if not isinstance(self.planned_completion_date, Unset):
            planned_completion_date = self.planned_completion_date.isoformat()

        end_user_contact: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.end_user_contact, Unset):
            end_user_contact = []
            for end_user_contact_item_data in self.end_user_contact:
                end_user_contact_item = end_user_contact_item_data.to_dict()
                end_user_contact.append(end_user_contact_item)



        appointment_slot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment_slot, Unset):
            appointment_slot = self.appointment_slot.to_dict()

        place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.place, Unset):
            place = self.place.to_dict()

        site_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site_access, Unset):
            site_access = self.site_access.to_dict()

        work_zone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.work_zone, Unset):
            work_zone = self.work_zone.to_dict()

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
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if appointment_sla is not UNSET:
            field_dict["appointmentSLA"] = appointment_sla
        if end_user_type is not UNSET:
            field_dict["endUserType"] = end_user_type
        if demand_type is not UNSET:
            field_dict["demandType"] = demand_type
        if appointment_type is not UNSET:
            field_dict["appointmentType"] = appointment_type
        if planned_completion_date is not UNSET:
            field_dict["plannedCompletionDate"] = planned_completion_date
        if end_user_contact is not UNSET:
            field_dict["endUserContact"] = end_user_contact
        if appointment_slot is not UNSET:
            field_dict["appointmentSlot"] = appointment_slot
        if place is not UNSET:
            field_dict["place"] = place
        if site_access is not UNSET:
            field_dict["siteAccess"] = site_access
        if work_zone is not UNSET:
            field_dict["workZone"] = work_zone
        if appointment_history is not UNSET:
            field_dict["appointmentHistory"] = appointment_history

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.opticomm_appointment_appointment_history_item import OpticommAppointmentAppointmentHistoryItem # noqa: PLC0415
        from ..models.opticomm_appointment_appointment_slot import OpticommAppointmentAppointmentSlot # noqa: PLC0415
        from ..models.opticomm_appointment_end_user_contact_item import OpticommAppointmentEndUserContactItem # noqa: PLC0415
        from ..models.opticomm_appointment_place import OpticommAppointmentPlace # noqa: PLC0415
        from ..models.opticomm_appointment_reason_code import OpticommAppointmentReasonCode # noqa: PLC0415
        from ..models.opticomm_appointment_site_access import OpticommAppointmentSiteAccess # noqa: PLC0415
        from ..models.opticomm_work_zone import OpticommWorkZone # noqa: PLC0415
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

        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: OpticommAppointmentReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = OpticommAppointmentReasonCode.from_dict(_reason_code)




        priority_assist = d.pop("priorityAssist", UNSET)

        appointment_sla = d.pop("appointmentSLA", UNSET)

        end_user_type = d.pop("endUserType", UNSET)

        demand_type = d.pop("demandType", UNSET)

        appointment_type = d.pop("appointmentType", UNSET)

        _planned_completion_date = d.pop("plannedCompletionDate", UNSET)
        planned_completion_date: datetime.datetime | Unset
        if isinstance(_planned_completion_date,  Unset):
            planned_completion_date = UNSET
        else:
            planned_completion_date = datetime.datetime.fromisoformat(_planned_completion_date)




        _end_user_contact = d.pop("endUserContact", UNSET)
        end_user_contact: list[OpticommAppointmentEndUserContactItem] | Unset = UNSET
        if _end_user_contact is not UNSET:
            end_user_contact = []
            for end_user_contact_item_data in _end_user_contact:
                end_user_contact_item = OpticommAppointmentEndUserContactItem.from_dict(end_user_contact_item_data)



                end_user_contact.append(end_user_contact_item)


        _appointment_slot = d.pop("appointmentSlot", UNSET)
        appointment_slot: OpticommAppointmentAppointmentSlot | Unset
        if isinstance(_appointment_slot,  Unset):
            appointment_slot = UNSET
        else:
            appointment_slot = OpticommAppointmentAppointmentSlot.from_dict(_appointment_slot)




        _place = d.pop("place", UNSET)
        place: OpticommAppointmentPlace | Unset
        if isinstance(_place,  Unset):
            place = UNSET
        else:
            place = OpticommAppointmentPlace.from_dict(_place)




        _site_access = d.pop("siteAccess", UNSET)
        site_access: OpticommAppointmentSiteAccess | Unset
        if isinstance(_site_access,  Unset):
            site_access = UNSET
        else:
            site_access = OpticommAppointmentSiteAccess.from_dict(_site_access)




        _work_zone = d.pop("workZone", UNSET)
        work_zone: OpticommWorkZone | Unset
        if isinstance(_work_zone,  Unset):
            work_zone = UNSET
        else:
            work_zone = OpticommWorkZone.from_dict(_work_zone)




        _appointment_history = d.pop("appointmentHistory", UNSET)
        appointment_history: list[OpticommAppointmentAppointmentHistoryItem] | Unset = UNSET
        if _appointment_history is not UNSET:
            appointment_history = []
            for appointment_history_item_data in _appointment_history:
                appointment_history_item = OpticommAppointmentAppointmentHistoryItem.from_dict(appointment_history_item_data)



                appointment_history.append(appointment_history_item)


        opticomm_appointment = cls(
            id=id,
            href=href,
            external_id=external_id,
            creation_date=creation_date,
            last_update=last_update,
            status=status,
            reason_code=reason_code,
            priority_assist=priority_assist,
            appointment_sla=appointment_sla,
            end_user_type=end_user_type,
            demand_type=demand_type,
            appointment_type=appointment_type,
            planned_completion_date=planned_completion_date,
            end_user_contact=end_user_contact,
            appointment_slot=appointment_slot,
            place=place,
            site_access=site_access,
            work_zone=work_zone,
            appointment_history=appointment_history,
        )


        opticomm_appointment.additional_properties = d
        return opticomm_appointment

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
