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
  from ..models.service_type import ServiceType





T = TypeVar("T", bound="ServiceTypes")



@_attrs_define
class ServiceTypes:
    """ Kinetix's Qualify Service Types document.

        Attributes:
            query_date_time (datetime.datetime | Unset): When this query was run
            action (str | Unset): The action taken by this query Example: Qualify Service Types.
            location_ref (str | Unset): The Address LOC # used in the query
            count (int | Unset): The number of returned items
            service_types (list[ServiceType] | Unset):
     """

    query_date_time: datetime.datetime | Unset = UNSET
    action: str | Unset = UNSET
    location_ref: str | Unset = UNSET
    count: int | Unset = UNSET
    service_types: list[ServiceType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.service_type import ServiceType # noqa: PLC0415
        query_date_time: str | Unset = UNSET
        if not isinstance(self.query_date_time, Unset):
            query_date_time = self.query_date_time.isoformat()

        action = self.action

        location_ref = self.location_ref

        count = self.count

        service_types: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.service_types, Unset):
            service_types = []
            for service_types_item_data in self.service_types:
                service_types_item = service_types_item_data.to_dict()
                service_types.append(service_types_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if query_date_time is not UNSET:
            field_dict["queryDateTime"] = query_date_time
        if action is not UNSET:
            field_dict["action"] = action
        if location_ref is not UNSET:
            field_dict["locationRef"] = location_ref
        if count is not UNSET:
            field_dict["count"] = count
        if service_types is not UNSET:
            field_dict["serviceTypes"] = service_types

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_type import ServiceType # noqa: PLC0415
        d = dict(src_dict)
        _query_date_time = d.pop("queryDateTime", UNSET)
        query_date_time: datetime.datetime | Unset
        if isinstance(_query_date_time,  Unset):
            query_date_time = UNSET
        else:
            query_date_time = datetime.datetime.fromisoformat(_query_date_time)




        action = d.pop("action", UNSET)

        location_ref = d.pop("locationRef", UNSET)

        count = d.pop("count", UNSET)

        _service_types = d.pop("serviceTypes", UNSET)
        service_types: list[ServiceType] | Unset = UNSET
        if _service_types is not UNSET:
            service_types = []
            for service_types_item_data in _service_types:
                service_types_item = ServiceType.from_dict(service_types_item_data)



                service_types.append(service_types_item)


        service_types = cls(
            query_date_time=query_date_time,
            action=action,
            location_ref=location_ref,
            count=count,
            service_types=service_types,
        )


        service_types.additional_properties = d
        return service_types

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
