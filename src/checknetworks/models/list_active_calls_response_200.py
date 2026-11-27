from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_active_calls_response_200_results_item import ListActiveCallsResponse200ResultsItem





T = TypeVar("T", bound="ListActiveCallsResponse200")



@_attrs_define
class ListActiveCallsResponse200:
    """ 
        Attributes:
            per_page (int | Unset):
            next_cursor (None | str | Unset): Pass back as `cursor` for the next page. It is `null` on the last page.
            results (list[ListActiveCallsResponse200ResultsItem] | Unset):
     """

    per_page: int | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    results: list[ListActiveCallsResponse200ResultsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_active_calls_response_200_results_item import ListActiveCallsResponse200ResultsItem # noqa: PLC0415
        per_page = self.per_page

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if per_page is not UNSET:
            field_dict["perPage"] = per_page
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_active_calls_response_200_results_item import ListActiveCallsResponse200ResultsItem # noqa: PLC0415
        d = dict(src_dict)
        per_page = d.pop("perPage", UNSET)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))


        _results = d.pop("results", UNSET)
        results: list[ListActiveCallsResponse200ResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = ListActiveCallsResponse200ResultsItem.from_dict(results_item_data)



                results.append(results_item)


        list_active_calls_response_200 = cls(
            per_page=per_page,
            next_cursor=next_cursor,
            results=results,
        )


        list_active_calls_response_200.additional_properties = d
        return list_active_calls_response_200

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
