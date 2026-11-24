from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.action import Action





T = TypeVar("T", bound="CurrentCondition")



@_attrs_define
class CurrentCondition:
    """ 
        Attributes:
            code (str | Unset):
            status (str | Unset):
            created_date_time (str | Unset):
            alert_message (str | Unset):
            summary (str | Unset):
            next_action (list[Action] | Unset):
     """

    code: str | Unset = UNSET
    status: str | Unset = UNSET
    created_date_time: str | Unset = UNSET
    alert_message: str | Unset = UNSET
    summary: str | Unset = UNSET
    next_action: list[Action] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.action import Action # noqa: PLC0415
        code = self.code

        status = self.status

        created_date_time = self.created_date_time

        alert_message = self.alert_message

        summary = self.summary

        next_action: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.next_action, Unset):
            next_action = []
            for next_action_item_data in self.next_action:
                next_action_item = next_action_item_data.to_dict()
                next_action.append(next_action_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if status is not UNSET:
            field_dict["status"] = status
        if created_date_time is not UNSET:
            field_dict["createdDateTime"] = created_date_time
        if alert_message is not UNSET:
            field_dict["alertMessage"] = alert_message
        if summary is not UNSET:
            field_dict["summary"] = summary
        if next_action is not UNSET:
            field_dict["nextAction"] = next_action

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action import Action # noqa: PLC0415
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        status = d.pop("status", UNSET)

        created_date_time = d.pop("createdDateTime", UNSET)

        alert_message = d.pop("alertMessage", UNSET)

        summary = d.pop("summary", UNSET)

        _next_action = d.pop("nextAction", UNSET)
        next_action: list[Action] | Unset = UNSET
        if _next_action is not UNSET:
            next_action = []
            for next_action_item_data in _next_action:
                next_action_item = Action.from_dict(next_action_item_data)



                next_action.append(next_action_item)


        current_condition = cls(
            code=code,
            status=status,
            created_date_time=created_date_time,
            alert_message=alert_message,
            summary=summary,
            next_action=next_action,
        )


        current_condition.additional_properties = d
        return current_condition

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
