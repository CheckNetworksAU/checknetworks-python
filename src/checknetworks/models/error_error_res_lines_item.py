from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.error_error_res_lines_item_choices_item import check_error_error_res_lines_item_choices_item
from ..models.error_error_res_lines_item_choices_item import ErrorErrorResLinesItemChoicesItem
from typing import cast






T = TypeVar("T", bound="ErrorErrorResLinesItem")



@_attrs_define
class ErrorErrorResLinesItem:
    """ 
        Attributes:
            username (str): The line's SIP username, as `/residential-lines/{username}` names it. Example: res-4821.
            name (str):  Example: Smith Home Phone.
            choices (list[ErrorErrorResLinesItemChoicesItem]):
     """

    username: str
    name: str
    choices: list[ErrorErrorResLinesItemChoicesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        username = self.username

        name = self.name

        choices = []
        for choices_item_data in self.choices:
            choices_item: str = choices_item_data
            choices.append(choices_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "username": username,
            "name": name,
            "choices": choices,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        username = d.pop("username")

        name = d.pop("name")

        choices = []
        _choices = d.pop("choices")
        for choices_item_data in (_choices):
            choices_item = check_error_error_res_lines_item_choices_item(choices_item_data)



            choices.append(choices_item)


        error_error_res_lines_item = cls(
            username=username,
            name=name,
            choices=choices,
        )


        error_error_res_lines_item.additional_properties = d
        return error_error_res_lines_item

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
