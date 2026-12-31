from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item")



@_attrs_define
class GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item:
    """ 
        Attributes:
            sku (str): The value to send as `plan`. Example: Opt-WSL2-1000-100.
            name (str):  Example: Home 1000.
            features (list[str]): What this plan has that theirs lacks. Empty when we find nothing.
     """

    sku: str
    name: str
    features: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        name = self.name

        features = self.features




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sku": sku,
            "name": name,
            "features": features,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sku = d.pop("sku")

        name = d.pop("name")

        features = cast(list[str], d.pop("features"))


        get_end_user_service_change_options_response_200_result_actions_item_plans_type_0_item = cls(
            sku=sku,
            name=name,
            features=features,
        )


        get_end_user_service_change_options_response_200_result_actions_item_plans_type_0_item.additional_properties = d
        return get_end_user_service_change_options_response_200_result_actions_item_plans_type_0_item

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
