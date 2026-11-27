from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="ListRetailPlanBaseCardsResponse200ResultsItem")



@_attrs_define
class ListRetailPlanBaseCardsResponse200ResultsItem:
    """ 
        Attributes:
            id (UUID | Unset): The card's public id. Example: 7a2c9e41-5b3d-4f86-8e1a-2d6b9f0c4e73.
            code (str | Unset):  Example: WS_BASE.
            name (str | Unset):  Example: Wholesale Voice.
            own_plan (bool | Unset): True for one of your own plans. False for a card you are billed on.
     """

    id: UUID | Unset = UNSET
    code: str | Unset = UNSET
    name: str | Unset = UNSET
    own_plan: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code = self.code

        name = self.name

        own_plan = self.own_plan


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if own_plan is not UNSET:
            field_dict["ownPlan"] = own_plan

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        code = d.pop("code", UNSET)

        name = d.pop("name", UNSET)

        own_plan = d.pop("ownPlan", UNSET)

        list_retail_plan_base_cards_response_200_results_item = cls(
            id=id,
            code=code,
            name=name,
            own_plan=own_plan,
        )


        list_retail_plan_base_cards_response_200_results_item.additional_properties = d
        return list_retail_plan_base_cards_response_200_results_item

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
