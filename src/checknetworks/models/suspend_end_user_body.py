from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.suspend_end_user_body_reason_type import check_suspend_end_user_body_reason_type
from ..models.suspend_end_user_body_reason_type import SuspendEndUserBodyReasonType
from typing import cast






T = TypeVar("T", bound="SuspendEndUserBody")



@_attrs_define
class SuspendEndUserBody:
    """ 
        Attributes:
            reason (str): Why, shown on the end user as `suspendReason`. Example: Unpaid since March.
            reason_type (SuspendEndUserBodyReasonType): Why you are suspending them. `nonPayment` emails the end user
                the suspension notice; `other` sends none. Carried on the
                `endUser.suspended` webhook.
                 Example: nonPayment.
     """

    reason: str
    reason_type: SuspendEndUserBodyReasonType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        reason_type: str = self.reason_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
            "reasonType": reason_type,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        reason_type = check_suspend_end_user_body_reason_type(d.pop("reasonType"))




        suspend_end_user_body = cls(
            reason=reason,
            reason_type=reason_type,
        )


        suspend_end_user_body.additional_properties = d
        return suspend_end_user_body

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
