from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateColocationVisitBody")



@_attrs_define
class CreateColocationVisitBody:
    """ 
        Attributes:
            visitor_ids (list[UUID]): The visitors, by their ids from `GET /colocation/services/{id}/authorised-people`.
            visit_date (datetime.date):  Example: 2027-01-12.
            arrive_from (str):  Example: 09:00.
            arrive_to (str):  Example: 11:00.
            reason (str):
     """

    visitor_ids: list[UUID]
    visit_date: datetime.date
    arrive_from: str
    arrive_to: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        visitor_ids = []
        for visitor_ids_item_data in self.visitor_ids:
            visitor_ids_item = str(visitor_ids_item_data)
            visitor_ids.append(visitor_ids_item)



        visit_date = self.visit_date.isoformat()

        arrive_from = self.arrive_from

        arrive_to = self.arrive_to

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "visitorIds": visitor_ids,
            "visitDate": visit_date,
            "arriveFrom": arrive_from,
            "arriveTo": arrive_to,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        visitor_ids = []
        _visitor_ids = d.pop("visitorIds")
        for visitor_ids_item_data in (_visitor_ids):
            visitor_ids_item = UUID(visitor_ids_item_data)



            visitor_ids.append(visitor_ids_item)


        visit_date = datetime.date.fromisoformat(d.pop("visitDate"))




        arrive_from = d.pop("arriveFrom")

        arrive_to = d.pop("arriveTo")

        reason = d.pop("reason")

        create_colocation_visit_body = cls(
            visitor_ids=visitor_ids,
            visit_date=visit_date,
            arrive_from=arrive_from,
            arrive_to=arrive_to,
            reason=reason,
        )


        create_colocation_visit_body.additional_properties = d
        return create_colocation_visit_body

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
