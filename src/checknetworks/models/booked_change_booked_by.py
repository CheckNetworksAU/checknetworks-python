from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.booked_change_booked_by_type import BookedChangeBookedByType
from ..models.booked_change_booked_by_type import check_booked_change_booked_by_type
from typing import cast






T = TypeVar("T", bound="BookedChangeBookedBy")



@_attrs_define
class BookedChangeBookedBy:
    """ 
        Attributes:
            type_ (BookedChangeBookedByType): `user`: one of your portal users. `apiKey`: one of your API keys.
                `checkNetworks`: our staff, at your request. `system`: booked by the platform itself.
            name (None | str): The user's or the key's name; null for Check Networks and the platform.
     """

    type_: BookedChangeBookedByType
    name: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_: str = self.type_

        name: None | str
        name = self.name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "name": name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = check_booked_change_booked_by_type(d.pop("type"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        booked_change_booked_by = cls(
            type_=type_,
            name=name,
        )


        booked_change_booked_by.additional_properties = d
        return booked_change_booked_by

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
