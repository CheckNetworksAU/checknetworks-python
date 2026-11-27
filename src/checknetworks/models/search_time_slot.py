from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.appointment import Appointment
  from ..models.available_time_slot import AvailableTimeSlot
  from ..models.related_entity import RelatedEntity
  from ..models.related_place import RelatedPlace
  from ..models.time_slot import TimeSlot
  from ..models.work_zone import WorkZone





T = TypeVar("T", bound="SearchTimeSlot")



@_attrs_define
class SearchTimeSlot:
    """ 
        Attributes:
            demand_type (str | Unset): Value for Demand Type
            search_date (str | Unset): Date Time of the search
            priority_assist (str | Unset): Priority Assistance requested for Appointment?
            appointment_sla (str | Unset): Appointment SLA
            appointment (Appointment | Unset):
            place (RelatedPlace | Unset):
            work_zone (WorkZone | Unset):
            related_entity (list[RelatedEntity] | Unset): Related Entities for the Appointment
            requested_time_slot (TimeSlot | Unset):
            available_time_slot (list[AvailableTimeSlot] | Unset): List of available time slots
     """

    demand_type: str | Unset = UNSET
    search_date: str | Unset = UNSET
    priority_assist: str | Unset = UNSET
    appointment_sla: str | Unset = UNSET
    appointment: Appointment | Unset = UNSET
    place: RelatedPlace | Unset = UNSET
    work_zone: WorkZone | Unset = UNSET
    related_entity: list[RelatedEntity] | Unset = UNSET
    requested_time_slot: TimeSlot | Unset = UNSET
    available_time_slot: list[AvailableTimeSlot] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.appointment import Appointment # noqa: PLC0415
        from ..models.available_time_slot import AvailableTimeSlot # noqa: PLC0415
        from ..models.related_entity import RelatedEntity # noqa: PLC0415
        from ..models.related_place import RelatedPlace # noqa: PLC0415
        from ..models.time_slot import TimeSlot # noqa: PLC0415
        from ..models.work_zone import WorkZone # noqa: PLC0415
        demand_type = self.demand_type

        search_date = self.search_date

        priority_assist = self.priority_assist

        appointment_sla = self.appointment_sla

        appointment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.appointment, Unset):
            appointment = self.appointment.to_dict()

        place: dict[str, Any] | Unset = UNSET
        if not isinstance(self.place, Unset):
            place = self.place.to_dict()

        work_zone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.work_zone, Unset):
            work_zone = self.work_zone.to_dict()

        related_entity: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.related_entity, Unset):
            related_entity = []
            for related_entity_item_data in self.related_entity:
                related_entity_item = related_entity_item_data.to_dict()
                related_entity.append(related_entity_item)



        requested_time_slot: dict[str, Any] | Unset = UNSET
        if not isinstance(self.requested_time_slot, Unset):
            requested_time_slot = self.requested_time_slot.to_dict()

        available_time_slot: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.available_time_slot, Unset):
            available_time_slot = []
            for available_time_slot_item_data in self.available_time_slot:
                available_time_slot_item = available_time_slot_item_data.to_dict()
                available_time_slot.append(available_time_slot_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if demand_type is not UNSET:
            field_dict["demandType"] = demand_type
        if search_date is not UNSET:
            field_dict["searchDate"] = search_date
        if priority_assist is not UNSET:
            field_dict["priorityAssist"] = priority_assist
        if appointment_sla is not UNSET:
            field_dict["appointmentSLA"] = appointment_sla
        if appointment is not UNSET:
            field_dict["appointment"] = appointment
        if place is not UNSET:
            field_dict["place"] = place
        if work_zone is not UNSET:
            field_dict["workZone"] = work_zone
        if related_entity is not UNSET:
            field_dict["relatedEntity"] = related_entity
        if requested_time_slot is not UNSET:
            field_dict["requestedTimeSlot"] = requested_time_slot
        if available_time_slot is not UNSET:
            field_dict["availableTimeSlot"] = available_time_slot

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.appointment import Appointment # noqa: PLC0415
        from ..models.available_time_slot import AvailableTimeSlot # noqa: PLC0415
        from ..models.related_entity import RelatedEntity # noqa: PLC0415
        from ..models.related_place import RelatedPlace # noqa: PLC0415
        from ..models.time_slot import TimeSlot # noqa: PLC0415
        from ..models.work_zone import WorkZone # noqa: PLC0415
        d = dict(src_dict)
        demand_type = d.pop("demandType", UNSET)

        search_date = d.pop("searchDate", UNSET)

        priority_assist = d.pop("priorityAssist", UNSET)

        appointment_sla = d.pop("appointmentSLA", UNSET)

        _appointment = d.pop("appointment", UNSET)
        appointment: Appointment | Unset
        if isinstance(_appointment,  Unset):
            appointment = UNSET
        else:
            appointment = Appointment.from_dict(_appointment)




        _place = d.pop("place", UNSET)
        place: RelatedPlace | Unset
        if isinstance(_place,  Unset):
            place = UNSET
        else:
            place = RelatedPlace.from_dict(_place)




        _work_zone = d.pop("workZone", UNSET)
        work_zone: WorkZone | Unset
        if isinstance(_work_zone,  Unset):
            work_zone = UNSET
        else:
            work_zone = WorkZone.from_dict(_work_zone)




        _related_entity = d.pop("relatedEntity", UNSET)
        related_entity: list[RelatedEntity] | Unset = UNSET
        if _related_entity is not UNSET:
            related_entity = []
            for related_entity_item_data in _related_entity:
                related_entity_item = RelatedEntity.from_dict(related_entity_item_data)



                related_entity.append(related_entity_item)


        _requested_time_slot = d.pop("requestedTimeSlot", UNSET)
        requested_time_slot: TimeSlot | Unset
        if isinstance(_requested_time_slot,  Unset):
            requested_time_slot = UNSET
        else:
            requested_time_slot = TimeSlot.from_dict(_requested_time_slot)




        _available_time_slot = d.pop("availableTimeSlot", UNSET)
        available_time_slot: list[AvailableTimeSlot] | Unset = UNSET
        if _available_time_slot is not UNSET:
            available_time_slot = []
            for available_time_slot_item_data in _available_time_slot:
                available_time_slot_item = AvailableTimeSlot.from_dict(available_time_slot_item_data)



                available_time_slot.append(available_time_slot_item)


        search_time_slot = cls(
            demand_type=demand_type,
            search_date=search_date,
            priority_assist=priority_assist,
            appointment_sla=appointment_sla,
            appointment=appointment,
            place=place,
            work_zone=work_zone,
            related_entity=related_entity,
            requested_time_slot=requested_time_slot,
            available_time_slot=available_time_slot,
        )


        search_time_slot.additional_properties = d
        return search_time_slot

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
