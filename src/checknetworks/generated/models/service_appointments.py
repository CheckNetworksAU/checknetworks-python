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
  from ..models.appointment_item import AppointmentItem





T = TypeVar("T", bound="ServiceAppointments")



@_attrs_define
class ServiceAppointments:
    """ 
        Attributes:
            service_ref (str | Unset): The Service to find the Appointments for
            query_date_time (datetime.datetime | Unset): When this query request was received
            count (int | Unset): The number of results
            appointments (list[AppointmentItem] | Unset):
     """

    service_ref: str | Unset = UNSET
    query_date_time: datetime.datetime | Unset = UNSET
    count: int | Unset = UNSET
    appointments: list[AppointmentItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.appointment_item import AppointmentItem # noqa: PLC0415
        service_ref = self.service_ref

        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        count = self.count

        appointments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.appointments, Unset):
            appointments = []
            for appointments_item_data in self.appointments:
                appointments_item = appointments_item_data.to_dict()
                appointments.append(appointments_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if service_ref is not UNSET:
            field_dict["serviceRef"] = service_ref
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if count is not UNSET:
            field_dict["count"] = count
        if appointments is not UNSET:
            field_dict["appointments"] = appointments

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.appointment_item import AppointmentItem # noqa: PLC0415
        d = dict(src_dict)
        service_ref = d.pop("serviceRef", UNSET)

        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        count = d.pop("count", UNSET)

        _appointments = d.pop("appointments", UNSET)
        appointments: list[AppointmentItem] | Unset = UNSET
        if _appointments is not UNSET:
            appointments = []
            for appointments_item_data in _appointments:
                appointments_item = AppointmentItem.from_dict(appointments_item_data)



                appointments.append(appointments_item)


        service_appointments = cls(
            service_ref=service_ref,
            query_date_time=query_date_time,
            count=count,
            appointments=appointments,
        )


        service_appointments.additional_properties = d
        return service_appointments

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
