from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ResourcePlanningSupportingResource")



@_attrs_define
class ResourcePlanningSupportingResource:
    """ The NTD / supporting resource at the location.

        Attributes:
            current_ntd (str | Unset): Current NTD version.
            disconnection_date (str | Unset): Disconnection date of the resource, when applicable.
            is_co_existence (bool | Unset): Whether the resource is in a co-existence state.
            type_ (str | Unset): Resource type (e.g. NTD).
     """

    current_ntd: str | Unset = UNSET
    disconnection_date: str | Unset = UNSET
    is_co_existence: bool | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        current_ntd = self.current_ntd

        disconnection_date = self.disconnection_date

        is_co_existence = self.is_co_existence

        type_ = self.type_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if current_ntd is not UNSET:
            field_dict["currentNTD"] = current_ntd
        if disconnection_date is not UNSET:
            field_dict["disconnectionDate"] = disconnection_date
        if is_co_existence is not UNSET:
            field_dict["isCoExistence"] = is_co_existence
        if type_ is not UNSET:
            field_dict["@type"] = type_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        current_ntd = d.pop("currentNTD", UNSET)

        disconnection_date = d.pop("disconnectionDate", UNSET)

        is_co_existence = d.pop("isCoExistence", UNSET)

        type_ = d.pop("@type", UNSET)

        resource_planning_supporting_resource = cls(
            current_ntd=current_ntd,
            disconnection_date=disconnection_date,
            is_co_existence=is_co_existence,
            type_=type_,
        )


        resource_planning_supporting_resource.additional_properties = d
        return resource_planning_supporting_resource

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
