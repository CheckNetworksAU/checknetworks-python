from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.appointment_history_item_party import AppointmentHistoryItemParty
from ..models.appointment_history_item_party import check_appointment_history_item_party
from ..models.appointment_history_item_type import AppointmentHistoryItemType
from ..models.appointment_history_item_type import check_appointment_history_item_type
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.reason_code import ReasonCode





T = TypeVar("T", bound="AppointmentHistoryItem")



@_attrs_define
class AppointmentHistoryItem:
    """ 
        Attributes:
            type_ (AppointmentHistoryItemType | Unset): The Type of History Item Example: BOOKED.
            timestamp (datetime.datetime | Unset): When the History Event was recorded
            reason_code (ReasonCode | Unset):
            party (AppointmentHistoryItemParty | Unset): The party responsible for the History Event Example: NBN.
     """

    type_: AppointmentHistoryItemType | Unset = UNSET
    timestamp: datetime.datetime | Unset = UNSET
    reason_code: ReasonCode | Unset = UNSET
    party: AppointmentHistoryItemParty | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        timestamp: str | Unset = UNSET
        if not isinstance(self.timestamp, Unset):
            timestamp = self.timestamp.isoformat()

        reason_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code.to_dict()

        party: str | Unset = UNSET
        if not isinstance(self.party, Unset):
            party = self.party



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if party is not UNSET:
            field_dict["party"] = party

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reason_code import ReasonCode # noqa: PLC0415
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: AppointmentHistoryItemType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_appointment_history_item_type(_type_)




        _timestamp = d.pop("timestamp", UNSET)
        timestamp: datetime.datetime | Unset
        if isinstance(_timestamp,  Unset):
            timestamp = UNSET
        else:
            timestamp = datetime.datetime.fromisoformat(_timestamp)




        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: ReasonCode | Unset
        if isinstance(_reason_code,  Unset):
            reason_code = UNSET
        else:
            reason_code = ReasonCode.from_dict(_reason_code)




        _party = d.pop("party", UNSET)
        party: AppointmentHistoryItemParty | Unset
        if isinstance(_party,  Unset):
            party = UNSET
        else:
            party = check_appointment_history_item_party(_party)




        appointment_history_item = cls(
            type_=type_,
            timestamp=timestamp,
            reason_code=reason_code,
            party=party,
        )


        appointment_history_item.additional_properties = d
        return appointment_history_item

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
