from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.network_outage import NetworkOutage





T = TypeVar("T", bound="NetworkOutages")



@_attrs_define
class NetworkOutages:
    """ Check Networks outages affecting your account's services, in the list envelope every list uses.

        Attributes:
            query_date_time (datetime.datetime): When this query was received, in UTC
            total (int): Number of outages matching the query
            page (int): The page number returned
            per_page (int): The number of outages per page
            results (list[NetworkOutage]):
     """

    query_date_time: datetime.datetime
    total: int
    page: int
    per_page: int
    results: list[NetworkOutage]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.network_outage import NetworkOutage # noqa: PLC0415
        query_date_time = self.query_date_time.isoformat()

        total = self.total

        page = self.page

        per_page = self.per_page

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "queryDateTime": query_date_time,
            "total": total,
            "page": page,
            "perPage": per_page,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_outage import NetworkOutage # noqa: PLC0415
        d = dict(src_dict)
        query_date_time = datetime.datetime.fromisoformat(d.pop("queryDateTime"))




        total = d.pop("total")

        page = d.pop("page")

        per_page = d.pop("perPage")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = NetworkOutage.from_dict(results_item_data)



            results.append(results_item)


        network_outages = cls(
            query_date_time=query_date_time,
            total=total,
            page=page,
            per_page=per_page,
            results=results,
        )


        network_outages.additional_properties = d
        return network_outages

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
