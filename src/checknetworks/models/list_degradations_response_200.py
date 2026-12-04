from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.account_service_degradation import AccountServiceDegradation





T = TypeVar("T", bound="ListDegradationsResponse200")



@_attrs_define
class ListDegradationsResponse200:
    """ 
        Attributes:
            query_date_time (datetime.datetime): When this query was received, in UTC
            total (int):
            page (int):
            per_page (int):
            results (list[AccountServiceDegradation]):
     """

    query_date_time: datetime.datetime
    total: int
    page: int
    per_page: int
    results: list[AccountServiceDegradation]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_service_degradation import AccountServiceDegradation # noqa: PLC0415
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
        from ..models.account_service_degradation import AccountServiceDegradation # noqa: PLC0415
        d = dict(src_dict)
        query_date_time = datetime.datetime.fromisoformat(d.pop("queryDateTime"))




        total = d.pop("total")

        page = d.pop("page")

        per_page = d.pop("perPage")

        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = AccountServiceDegradation.from_dict(results_item_data)



            results.append(results_item)


        list_degradations_response_200 = cls(
            query_date_time=query_date_time,
            total=total,
            page=page,
            per_page=per_page,
            results=results,
        )


        list_degradations_response_200.additional_properties = d
        return list_degradations_response_200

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
