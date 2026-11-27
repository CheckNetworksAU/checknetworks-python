from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.step_delegation_created_by_type import check_step_delegation_created_by_type
from ..models.step_delegation_created_by_type import StepDelegationCreatedByType
from typing import cast






T = TypeVar("T", bound="StepDelegationCreatedBy")



@_attrs_define
class StepDelegationCreatedBy:
    """ 
        Attributes:
            type_ (StepDelegationCreatedByType): A portal user or an API key handed it over.
            name (None | str): The user's or the key's name. Example: Order Sync.
     """

    type_: StepDelegationCreatedByType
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
        type_ = check_step_delegation_created_by_type(d.pop("type"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        step_delegation_created_by = cls(
            type_=type_,
            name=name,
        )


        step_delegation_created_by.additional_properties = d
        return step_delegation_created_by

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
