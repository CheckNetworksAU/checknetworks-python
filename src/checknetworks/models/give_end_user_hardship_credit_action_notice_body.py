from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.give_end_user_hardship_credit_action_notice_body_action import check_give_end_user_hardship_credit_action_notice_body_action
from ..models.give_end_user_hardship_credit_action_notice_body_action import GiveEndUserHardshipCreditActionNoticeBodyAction
from typing import cast
import datetime






T = TypeVar("T", bound="GiveEndUserHardshipCreditActionNoticeBody")



@_attrs_define
class GiveEndUserHardshipCreditActionNoticeBody:
    """ 
        Attributes:
            action (GiveEndUserHardshipCreditActionNoticeBodyAction):
            action_on (datetime.date): The first day you may do it.
            reasons (str):
            charges (str): Every charge that may apply, or that there are none.
            other_services (str): What happens to their other services.
     """

    action: GiveEndUserHardshipCreditActionNoticeBodyAction
    action_on: datetime.date
    reasons: str
    charges: str
    other_services: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        action: str = self.action

        action_on = self.action_on.isoformat()

        reasons = self.reasons

        charges = self.charges

        other_services = self.other_services


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "action": action,
            "actionOn": action_on,
            "reasons": reasons,
            "charges": charges,
            "otherServices": other_services,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = check_give_end_user_hardship_credit_action_notice_body_action(d.pop("action"))




        action_on = datetime.date.fromisoformat(d.pop("actionOn"))




        reasons = d.pop("reasons")

        charges = d.pop("charges")

        other_services = d.pop("otherServices")

        give_end_user_hardship_credit_action_notice_body = cls(
            action=action,
            action_on=action_on,
            reasons=reasons,
            charges=charges,
            other_services=other_services,
        )


        give_end_user_hardship_credit_action_notice_body.additional_properties = d
        return give_end_user_hardship_credit_action_notice_body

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
