from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.cdr import Cdr
  from ..models.list_cdrs_response_200_window import ListCdrsResponse200Window





T = TypeVar("T", bound="ListCdrsResponse200")



@_attrs_define
class ListCdrsResponse200:
    """ 
        Attributes:
            total (int | Unset): Number of CDRs matching the query, counted no further than 10,000. Absent on a cursor page.
            total_is_bounded (bool | Unset): True when more than 10,000 records match, so `total` reads 10,000. Absent on a
                cursor page.
            page (int | Unset): The current page number. Absent on a cursor page.
            per_page (int | Unset): The number of records returned per page.
            next_cursor (None | str | Unset): Pass back as `cursor` for the next page. It is `null` when this is the last
                page, the page was not full, or the list was sorted.
            window (ListCdrsResponse200Window | Unset): The window the records were read over. `from` is null for an invoice
                with no `from`.
            results (list[Cdr] | Unset):
     """

    total: int | Unset = UNSET
    total_is_bounded: bool | Unset = UNSET
    page: int | Unset = UNSET
    per_page: int | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    window: ListCdrsResponse200Window | Unset = UNSET
    results: list[Cdr] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cdr import Cdr # noqa: PLC0415
        from ..models.list_cdrs_response_200_window import ListCdrsResponse200Window # noqa: PLC0415
        total = self.total

        total_is_bounded = self.total_is_bounded

        page = self.page

        per_page = self.per_page

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        window: dict[str, Any] | Unset = UNSET
        if not isinstance(self.window, Unset):
            window = self.window.to_dict()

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
        if total is not UNSET:
            field_dict["total"] = total
        if total_is_bounded is not UNSET:
            field_dict["totalIsBounded"] = total_is_bounded
        if page is not UNSET:
            field_dict["page"] = page
        if per_page is not UNSET:
            field_dict["perPage"] = per_page
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if window is not UNSET:
            field_dict["window"] = window
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cdr import Cdr # noqa: PLC0415
        from ..models.list_cdrs_response_200_window import ListCdrsResponse200Window # noqa: PLC0415
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        total_is_bounded = d.pop("totalIsBounded", UNSET)

        page = d.pop("page", UNSET)

        per_page = d.pop("perPage", UNSET)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))


        _window = d.pop("window", UNSET)
        window: ListCdrsResponse200Window | Unset
        if isinstance(_window,  Unset):
            window = UNSET
        else:
            window = ListCdrsResponse200Window.from_dict(_window)




        _results = d.pop("results", UNSET)
        results: list[Cdr] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = Cdr.from_dict(results_item_data)



                results.append(results_item)


        list_cdrs_response_200 = cls(
            total=total,
            total_is_bounded=total_is_bounded,
            page=page,
            per_page=per_page,
            next_cursor=next_cursor,
            window=window,
            results=results,
        )


        list_cdrs_response_200.additional_properties = d
        return list_cdrs_response_200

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
