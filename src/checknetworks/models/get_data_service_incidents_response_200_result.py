from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_data_service_incidents_response_200_result_outages_item import GetDataServiceIncidentsResponse200ResultOutagesItem
  from ..models.network_outage import NetworkOutage
  from ..models.service_degradation import ServiceDegradation





T = TypeVar("T", bound="GetDataServiceIncidentsResponse200Result")



@_attrs_define
class GetDataServiceIncidentsResponse200Result:
    """ 
        Attributes:
            id (str):  Example: PRI000123456789.
            query_date_time (datetime.datetime):
            outages (list[GetDataServiceIncidentsResponse200ResultOutagesItem]):
            planned_work (list[NetworkOutage]):
            degradations (list[ServiceDegradation]):
     """

    id: str
    query_date_time: datetime.datetime
    outages: list[GetDataServiceIncidentsResponse200ResultOutagesItem]
    planned_work: list[NetworkOutage]
    degradations: list[ServiceDegradation]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_data_service_incidents_response_200_result_outages_item import GetDataServiceIncidentsResponse200ResultOutagesItem # noqa: PLC0415
        from ..models.network_outage import NetworkOutage # noqa: PLC0415
        from ..models.service_degradation import ServiceDegradation # noqa: PLC0415
        id = self.id

        query_date_time = self.query_date_time.isoformat()

        outages = []
        for outages_item_data in self.outages:
            outages_item = outages_item_data.to_dict()
            outages.append(outages_item)



        planned_work = []
        for planned_work_item_data in self.planned_work:
            planned_work_item = planned_work_item_data.to_dict()
            planned_work.append(planned_work_item)



        degradations = []
        for degradations_item_data in self.degradations:
            degradations_item = degradations_item_data.to_dict()
            degradations.append(degradations_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "queryDateTime": query_date_time,
            "outages": outages,
            "plannedWork": planned_work,
            "degradations": degradations,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_data_service_incidents_response_200_result_outages_item import GetDataServiceIncidentsResponse200ResultOutagesItem # noqa: PLC0415
        from ..models.network_outage import NetworkOutage # noqa: PLC0415
        from ..models.service_degradation import ServiceDegradation # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        query_date_time = datetime.datetime.fromisoformat(d.pop("queryDateTime"))




        outages = []
        _outages = d.pop("outages")
        for outages_item_data in (_outages):
            outages_item = GetDataServiceIncidentsResponse200ResultOutagesItem.from_dict(outages_item_data)



            outages.append(outages_item)


        planned_work = []
        _planned_work = d.pop("plannedWork")
        for planned_work_item_data in (_planned_work):
            planned_work_item = NetworkOutage.from_dict(planned_work_item_data)



            planned_work.append(planned_work_item)


        degradations = []
        _degradations = d.pop("degradations")
        for degradations_item_data in (_degradations):
            degradations_item = ServiceDegradation.from_dict(degradations_item_data)



            degradations.append(degradations_item)


        get_data_service_incidents_response_200_result = cls(
            id=id,
            query_date_time=query_date_time,
            outages=outages,
            planned_work=planned_work,
            degradations=degradations,
        )


        get_data_service_incidents_response_200_result.additional_properties = d
        return get_data_service_incidents_response_200_result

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
