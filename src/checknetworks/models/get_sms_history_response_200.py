from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_sms_history_response_200_results_item import GetSmsHistoryResponse200ResultsItem
  from ..models.get_sms_history_response_200_window import GetSmsHistoryResponse200Window





T = TypeVar("T", bound="GetSmsHistoryResponse200")



@_attrs_define
class GetSmsHistoryResponse200:
    """ 
        Attributes:
            per_page (int):
            next_cursor (None | str): Pass back as `cursor` for the next page. It is `null` on the last page, on a page that
                was not full, and on a sorted list.
            results (list[GetSmsHistoryResponse200ResultsItem]):
            total (int | Unset): Messages matching the query, counted no further than 10,000. Absent on a cursor page.
            total_is_bounded (bool | Unset): True when more than 10,000 messages match, so `total` reads 10,000. Absent on a
                cursor page.
            window (GetSmsHistoryResponse200Window | Unset): The window on when the message was sent that the page was read
                over.
            page (int | Unset): The page returned. Absent on a cursor page.
     """

    per_page: int
    next_cursor: None | str
    results: list[GetSmsHistoryResponse200ResultsItem]
    total: int | Unset = UNSET
    total_is_bounded: bool | Unset = UNSET
    window: GetSmsHistoryResponse200Window | Unset = UNSET
    page: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_sms_history_response_200_results_item import GetSmsHistoryResponse200ResultsItem # noqa: PLC0415
        from ..models.get_sms_history_response_200_window import GetSmsHistoryResponse200Window # noqa: PLC0415
        per_page = self.per_page

        next_cursor: None | str
        next_cursor = self.next_cursor

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        total = self.total

        total_is_bounded = self.total_is_bounded

        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()

        page = self.page


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "perPage": per_page,
            "nextCursor": next_cursor,
            "results": results,
        })
        if total is not UNSET:
            field_dict["total"] = total
        if total_is_bounded is not UNSET:
            field_dict["totalIsBounded"] = total_is_bounded
        if window is not UNSET:
            field_dict["window"] = window
        if page is not UNSET:
            field_dict["page"] = page

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_sms_history_response_200_results_item import GetSmsHistoryResponse200ResultsItem # noqa: PLC0415
        from ..models.get_sms_history_response_200_window import GetSmsHistoryResponse200Window # noqa: PLC0415
        d = dict(src_dict)
        per_page = d.pop("perPage")

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor"))


        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = GetSmsHistoryResponse200ResultsItem.from_dict(results_item_data)



            results.append(results_item)


        total = d.pop("total", UNSET)

        total_is_bounded = d.pop("totalIsBounded", UNSET)

        _window = d.pop("window", UNSET)
        window: GetSmsHistoryResponse200Window | Unset
        if isinstance(_window,  Unset):
            window = UNSET
        else:
            window = GetSmsHistoryResponse200Window.from_dict(_window)




        page = d.pop("page", UNSET)

        get_sms_history_response_200 = cls(
            per_page=per_page,
            next_cursor=next_cursor,
            results=results,
            total=total,
            total_is_bounded=total_is_bounded,
            window=window,
            page=page,
        )


        get_sms_history_response_200.additional_properties = d
        return get_sms_history_response_200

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
