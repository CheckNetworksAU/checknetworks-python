from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.account_security import AccountSecurity





T = TypeVar("T", bound="GetAccountSecurityResponse200")



@_attrs_define
class GetAccountSecurityResponse200:
    """ 
        Attributes:
            result (AccountSecurity): Your account's security settings, as on Company Settings > Security. You can only read
                them here. An Owner or Admin changes them in the portal.
     """

    result: AccountSecurity
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_security import AccountSecurity # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_security import AccountSecurity # noqa: PLC0415
        d = dict(src_dict)
        result = AccountSecurity.from_dict(d.pop("result"))




        get_account_security_response_200 = cls(
            result=result,
        )


        get_account_security_response_200.additional_properties = d
        return get_account_security_response_200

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
