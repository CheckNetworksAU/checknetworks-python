from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.outages_type import check_outages_type
from ..models.outages_type import OutagesType
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.outage import Outage





T = TypeVar("T", bound="Outages")



@_attrs_define
class Outages:
    """ 
        Attributes:
            reference (str | Unset): The Reference # to find Outages for
            type_ (OutagesType | Unset): What type of record to find the Outages for Example: AVC.
            query_date_time (datetime.datetime | Unset): When this query was received
            current_outages (list[Outage] | Unset):
            planned_outages (list[Outage] | Unset):
            recent_outages (list[Outage] | Unset):
     """

    reference: str | Unset = UNSET
    type_: OutagesType | Unset = UNSET
    query_date_time: datetime.datetime | Unset = UNSET
    current_outages: list[Outage] | Unset = UNSET
    planned_outages: list[Outage] | Unset = UNSET
    recent_outages: list[Outage] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.outage import Outage # noqa: PLC0415
        reference = self.reference

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        current_outages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.current_outages, Unset):
            current_outages = []
            for current_outages_item_data in self.current_outages:
                current_outages_item = current_outages_item_data.to_dict()
                current_outages.append(current_outages_item)



        planned_outages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.planned_outages, Unset):
            planned_outages = []
            for planned_outages_item_data in self.planned_outages:
                planned_outages_item = planned_outages_item_data.to_dict()
                planned_outages.append(planned_outages_item)



        recent_outages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recent_outages, Unset):
            recent_outages = []
            for recent_outages_item_data in self.recent_outages:
                recent_outages_item = recent_outages_item_data.to_dict()
                recent_outages.append(recent_outages_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if reference is not UNSET:
            field_dict["reference"] = reference
        if type_ is not UNSET:
            field_dict["type"] = type_
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if current_outages is not UNSET:
            field_dict["currentOutages"] = current_outages
        if planned_outages is not UNSET:
            field_dict["plannedOutages"] = planned_outages
        if recent_outages is not UNSET:
            field_dict["recentOutages"] = recent_outages

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outage import Outage # noqa: PLC0415
        d = dict(src_dict)
        reference = d.pop("reference", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: OutagesType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_outages_type(_type_)




        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        _current_outages = d.pop("currentOutages", UNSET)
        current_outages: list[Outage] | Unset = UNSET
        if _current_outages is not UNSET:
            current_outages = []
            for current_outages_item_data in _current_outages:
                current_outages_item = Outage.from_dict(current_outages_item_data)



                current_outages.append(current_outages_item)


        _planned_outages = d.pop("plannedOutages", UNSET)
        planned_outages: list[Outage] | Unset = UNSET
        if _planned_outages is not UNSET:
            planned_outages = []
            for planned_outages_item_data in _planned_outages:
                planned_outages_item = Outage.from_dict(planned_outages_item_data)



                planned_outages.append(planned_outages_item)


        _recent_outages = d.pop("recentOutages", UNSET)
        recent_outages: list[Outage] | Unset = UNSET
        if _recent_outages is not UNSET:
            recent_outages = []
            for recent_outages_item_data in _recent_outages:
                recent_outages_item = Outage.from_dict(recent_outages_item_data)



                recent_outages.append(recent_outages_item)


        outages = cls(
            reference=reference,
            type_=type_,
            query_date_time=query_date_time,
            current_outages=current_outages,
            planned_outages=planned_outages,
            recent_outages=recent_outages,
        )


        outages.additional_properties = d
        return outages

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
