from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_data_service_sessions_response_200_source import check_get_data_service_sessions_response_200_source
from ..models.get_data_service_sessions_response_200_source import GetDataServiceSessionsResponse200Source
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.get_data_service_sessions_response_200_results_item import GetDataServiceSessionsResponse200ResultsItem





T = TypeVar("T", bound="GetDataServiceSessionsResponse200")



@_attrs_define
class GetDataServiceSessionsResponse200:
    """ 
        Attributes:
            total (int):
            page (int):
            per_page (int):
            source (GetDataServiceSessionsResponse200Source): Where the sessions were read.
            retrieved_at (datetime.datetime | None): For `opticomm`, when Opticomm answered the test these sessions are
                from. It is null when none has been answered yet. It is null for `checknetworks`, which is current.
            results (list[GetDataServiceSessionsResponse200ResultsItem]):
     """

    total: int
    page: int
    per_page: int
    source: GetDataServiceSessionsResponse200Source
    retrieved_at: datetime.datetime | None
    results: list[GetDataServiceSessionsResponse200ResultsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_data_service_sessions_response_200_results_item import GetDataServiceSessionsResponse200ResultsItem # noqa: PLC0415
        total = self.total

        page = self.page

        per_page = self.per_page

        source: str = self.source

        retrieved_at: None | str
        if isinstance(self.retrieved_at, datetime.datetime):
            retrieved_at = self.retrieved_at.isoformat()
        else:
            retrieved_at = self.retrieved_at

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "total": total,
            "page": page,
            "perPage": per_page,
            "source": source,
            "retrievedAt": retrieved_at,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_data_service_sessions_response_200_results_item import GetDataServiceSessionsResponse200ResultsItem # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total")

        page = d.pop("page")

        per_page = d.pop("perPage")

        source = check_get_data_service_sessions_response_200_source(d.pop("source"))




        def _parse_retrieved_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retrieved_at_type_0 = datetime.datetime.fromisoformat(data)



                return retrieved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        retrieved_at = _parse_retrieved_at(d.pop("retrievedAt"))


        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = GetDataServiceSessionsResponse200ResultsItem.from_dict(results_item_data)



            results.append(results_item)


        get_data_service_sessions_response_200 = cls(
            total=total,
            page=page,
            per_page=per_page,
            source=source,
            retrieved_at=retrieved_at,
            results=results,
        )


        get_data_service_sessions_response_200.additional_properties = d
        return get_data_service_sessions_response_200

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
