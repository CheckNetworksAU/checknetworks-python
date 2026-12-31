from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_end_user_service_change_options_response_200_result_actions_item_action import check_get_end_user_service_change_options_response_200_result_actions_item_action
from ..models.get_end_user_service_change_options_response_200_result_actions_item_action import GetEndUserServiceChangeOptionsResponse200ResultActionsItemAction
from ..models.get_end_user_service_change_options_response_200_result_actions_item_mode import check_get_end_user_service_change_options_response_200_result_actions_item_mode
from ..models.get_end_user_service_change_options_response_200_result_actions_item_mode import GetEndUserServiceChangeOptionsResponse200ResultActionsItemMode
from typing import cast

if TYPE_CHECKING:
  from ..models.get_end_user_service_change_options_response_200_result_actions_item_plans_type_0_item import GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item
  from ..models.get_end_user_service_change_options_response_200_result_actions_item_show_type_0 import GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0





T = TypeVar("T", bound="GetEndUserServiceChangeOptionsResponse200ResultActionsItem")



@_attrs_define
class GetEndUserServiceChangeOptionsResponse200ResultActionsItem:
    """ 
        Attributes:
            action (GetEndUserServiceChangeOptionsResponse200ResultActionsItemAction):
            mode (GetEndUserServiceChangeOptionsResponse200ResultActionsItemMode):
            plans (list[GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item] | None): The plans to
                choose from, for a plan change placed at once. Otherwise null.
            show (GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0 | None): What to show them before a
                plan change, whichever plan they pick. Null for every other change.
     """

    action: GetEndUserServiceChangeOptionsResponse200ResultActionsItemAction
    mode: GetEndUserServiceChangeOptionsResponse200ResultActionsItemMode
    plans: list[GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item] | None
    show: GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_end_user_service_change_options_response_200_result_actions_item_plans_type_0_item import GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item # noqa: PLC0415
        from ..models.get_end_user_service_change_options_response_200_result_actions_item_show_type_0 import GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0 # noqa: PLC0415
        action: str = self.action

        mode: str = self.mode

        plans: list[dict[str, Any]] | None
        if isinstance(self.plans, list):
            plans = []
            for plans_type_0_item_data in self.plans:
                plans_type_0_item = plans_type_0_item_data.to_dict()
                plans.append(plans_type_0_item)


        else:
            plans = self.plans

        show: dict[str, Any] | None
        if isinstance(self.show, GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0):
            show = self.show.to_dict()
        else:
            show = self.show


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
            "mode": mode,
            "plans": plans,
            "show": show,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_end_user_service_change_options_response_200_result_actions_item_plans_type_0_item import GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item # noqa: PLC0415
        from ..models.get_end_user_service_change_options_response_200_result_actions_item_show_type_0 import GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0 # noqa: PLC0415
        d = dict(src_dict)
        action = check_get_end_user_service_change_options_response_200_result_actions_item_action(d.pop("action"))




        mode = check_get_end_user_service_change_options_response_200_result_actions_item_mode(d.pop("mode"))




        def _parse_plans(data: object) -> list[GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                plans_type_0 = []
                _plans_type_0 = data
                for plans_type_0_item_data in (_plans_type_0):
                    plans_type_0_item = GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item.from_dict(plans_type_0_item_data)



                    plans_type_0.append(plans_type_0_item)

                return plans_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetEndUserServiceChangeOptionsResponse200ResultActionsItemPlansType0Item] | None, data)

        plans = _parse_plans(d.pop("plans"))


        def _parse_show(data: object) -> GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                show_type_0 = GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0.from_dict(data)



                return show_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetEndUserServiceChangeOptionsResponse200ResultActionsItemShowType0 | None, data)

        show = _parse_show(d.pop("show"))


        get_end_user_service_change_options_response_200_result_actions_item = cls(
            action=action,
            mode=mode,
            plans=plans,
            show=show,
        )


        get_end_user_service_change_options_response_200_result_actions_item.additional_properties = d
        return get_end_user_service_change_options_response_200_result_actions_item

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
