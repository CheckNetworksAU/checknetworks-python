from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.account_user import AccountUser





T = TypeVar("T", bound="ResetAccountUserTwoFactorResponse200")



@_attrs_define
class ResetAccountUserTwoFactorResponse200:
    """ 
        Attributes:
            result (AccountUser): A staff login on your wholesale account.
            reset (bool): Whether there was a second factor to clear.
     """

    result: AccountUser
    reset: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_user import AccountUser # noqa: PLC0415
        result = self.result.to_dict()

        reset = self.reset


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
            "reset": reset,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_user import AccountUser # noqa: PLC0415
        d = dict(src_dict)
        result = AccountUser.from_dict(d.pop("result"))




        reset = d.pop("reset")

        reset_account_user_two_factor_response_200 = cls(
            result=result,
            reset=reset,
        )


        reset_account_user_two_factor_response_200.additional_properties = d
        return reset_account_user_two_factor_response_200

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
