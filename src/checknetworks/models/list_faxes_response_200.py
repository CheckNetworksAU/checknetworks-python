from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.fax_document import FaxDocument





T = TypeVar("T", bound="ListFaxesResponse200")



@_attrs_define
class ListFaxesResponse200:
    """ 
        Attributes:
            per_page (int):
            next_cursor (None | str): Pass back as `cursor` for the next page. It is `null` on the last page.
            results (list[FaxDocument]):
     """

    per_page: int
    next_cursor: None | str
    results: list[FaxDocument]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.fax_document import FaxDocument # noqa: PLC0415
        per_page = self.per_page

        next_cursor: None | str
        next_cursor = self.next_cursor

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "perPage": per_page,
            "nextCursor": next_cursor,
            "results": results,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fax_document import FaxDocument # noqa: PLC0415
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
            results_item = FaxDocument.from_dict(results_item_data)



            results.append(results_item)


        list_faxes_response_200 = cls(
            per_page=per_page,
            next_cursor=next_cursor,
            results=results,
        )


        list_faxes_response_200.additional_properties = d
        return list_faxes_response_200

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
