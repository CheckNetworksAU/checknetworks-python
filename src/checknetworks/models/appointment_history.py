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
  from ..models.appointment_history_item import AppointmentHistoryItem





T = TypeVar("T", bound="AppointmentHistory")



@_attrs_define
class AppointmentHistory:
    """ 
        Attributes:
            id (str | Unset): NBN Reference ID for the appointment
            query_date_time (datetime.datetime | Unset): When the query request was received
            history (list[AppointmentHistoryItem] | Unset):
     """

    id: str | Unset = UNSET
    query_date_time: datetime.datetime | Unset = UNSET
    history: list[AppointmentHistoryItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.appointment_history_item import AppointmentHistoryItem # noqa: PLC0415
        id = self.id

        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.appointment_history_item import AppointmentHistoryItem # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        _history = d.pop("history", UNSET)
        history: list[AppointmentHistoryItem] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = AppointmentHistoryItem.from_dict(history_item_data)



                history.append(history_item)


        appointment_history = cls(
            id=id,
            query_date_time=query_date_time,
            history=history,
        )


        appointment_history.additional_properties = d
        return appointment_history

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
