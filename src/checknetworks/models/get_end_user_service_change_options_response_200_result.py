from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_end_user_service_change_options_response_200_result_actions_item import GetEndUserServiceChangeOptionsResponse200ResultActionsItem





T = TypeVar("T", bound="GetEndUserServiceChangeOptionsResponse200Result")



@_attrs_define
class GetEndUserServiceChangeOptionsResponse200Result:
    """ 
        Attributes:
            actions (list[GetEndUserServiceChangeOptionsResponse200ResultActionsItem]):
     """

    actions: list[GetEndUserServiceChangeOptionsResponse200ResultActionsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_end_user_service_change_options_response_200_result_actions_item import GetEndUserServiceChangeOptionsResponse200ResultActionsItem # noqa: PLC0415
        actions = []
        for actions_item_data in self.actions:
            actions_item = actions_item_data.to_dict()
            actions.append(actions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "actions": actions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_end_user_service_change_options_response_200_result_actions_item import GetEndUserServiceChangeOptionsResponse200ResultActionsItem # noqa: PLC0415
        d = dict(src_dict)
        actions = []
        _actions = d.pop("actions")
        for actions_item_data in (_actions):
            actions_item = GetEndUserServiceChangeOptionsResponse200ResultActionsItem.from_dict(actions_item_data)



            actions.append(actions_item)


        get_end_user_service_change_options_response_200_result = cls(
            actions=actions,
        )


        get_end_user_service_change_options_response_200_result.additional_properties = d
        return get_end_user_service_change_options_response_200_result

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
