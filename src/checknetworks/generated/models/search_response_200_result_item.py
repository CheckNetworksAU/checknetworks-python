from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.search_response_200_result_item_type import check_search_response_200_result_item_type
from ..models.search_response_200_result_item_type import SearchResponse200ResultItemType
from typing import cast






T = TypeVar("T", bound="SearchResponse200ResultItem")



@_attrs_define
class SearchResponse200ResultItem:
    """ 
        Attributes:
            type_ (SearchResponse200ResultItemType):
            id (None | str): How the API names it: the number, the trunk's SIP username,
                the service id, the order id, the end user's number, the
                port's reference, the emergency address id, the ticket
                reference or the invoice id.
            label (str):
            sublabel (None | str):
            href (None | str):
     """

    type_: SearchResponse200ResultItemType
    id: None | str
    label: str
    sublabel: None | str
    href: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        id: None | str
        id = self.id

        label = self.label

        sublabel: None | str
        sublabel = self.sublabel

        href: None | str
        href = self.href


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "id": id,
            "label": label,
            "sublabel": sublabel,
            "href": href,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_search_response_200_result_item_type(d.pop("type"))




        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        label = d.pop("label")

        def _parse_sublabel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sublabel = _parse_sublabel(d.pop("sublabel"))


        def _parse_href(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        href = _parse_href(d.pop("href"))


        search_response_200_result_item = cls(
            type_=type_,
            id=id,
            label=label,
            sublabel=sublabel,
            href=href,
        )


        search_response_200_result_item.additional_properties = d
        return search_response_200_result_item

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
