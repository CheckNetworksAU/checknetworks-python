from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.send_end_user_login_password_reset_response_200_result_outcome import check_send_end_user_login_password_reset_response_200_result_outcome
from ..models.send_end_user_login_password_reset_response_200_result_outcome import SendEndUserLoginPasswordResetResponse200ResultOutcome
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SendEndUserLoginPasswordResetResponse200Result")



@_attrs_define
class SendEndUserLoginPasswordResetResponse200Result:
    """ 
        Attributes:
            login_id (UUID):
            sent (bool):
            outcome (SendEndUserLoginPasswordResetResponse200ResultOutcome): What became of the reset.
     """

    login_id: UUID
    sent: bool
    outcome: SendEndUserLoginPasswordResetResponse200ResultOutcome
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        login_id = str(self.login_id)

        sent = self.sent

        outcome: str = self.outcome


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "loginId": login_id,
            "sent": sent,
            "outcome": outcome,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        login_id = UUID(d.pop("loginId"))




        sent = d.pop("sent")

        outcome = check_send_end_user_login_password_reset_response_200_result_outcome(d.pop("outcome"))




        send_end_user_login_password_reset_response_200_result = cls(
            login_id=login_id,
            sent=sent,
            outcome=outcome,
        )


        send_end_user_login_password_reset_response_200_result.additional_properties = d
        return send_end_user_login_password_reset_response_200_result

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
