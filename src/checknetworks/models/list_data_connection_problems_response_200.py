from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.data_service_connection_problem import DataServiceConnectionProblem





T = TypeVar("T", bound="ListDataConnectionProblemsResponse200")



@_attrs_define
class ListDataConnectionProblemsResponse200:
    """ 
        Attributes:
            total (int): Every service that matches, across all pages.
            page (int):
            per_page (int):
            results (list[DataServiceConnectionProblem]):
            dropout_hours (int): The hours dropouts are counted over. Example: 24.
            window_start (datetime.datetime): When the dropout window starts.
     """

    total: int
    page: int
    per_page: int
    results: list[DataServiceConnectionProblem]
    dropout_hours: int
    window_start: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.data_service_connection_problem import DataServiceConnectionProblem # noqa: PLC0415
        total = self.total

        page = self.page

        per_page = self.per_page

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        dropout_hours = self.dropout_hours

        window_start = self.window_start.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "total": total,
            "page": page,
            "perPage": per_page,
            "results": results,
            "dropoutHours": dropout_hours,
            "windowStart": window_start,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_service_connection_problem import DataServiceConnectionProblem # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total")

        page = d.pop("page")

        per_page = d.pop("perPage")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = DataServiceConnectionProblem.from_dict(results_item_data)



            results.append(results_item)


        dropout_hours = d.pop("dropoutHours")

        window_start = datetime.datetime.fromisoformat(d.pop("windowStart"))




        list_data_connection_problems_response_200 = cls(
            total=total,
            page=page,
            per_page=per_page,
            results=results,
            dropout_hours=dropout_hours,
            window_start=window_start,
        )


        list_data_connection_problems_response_200.additional_properties = d
        return list_data_connection_problems_response_200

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
