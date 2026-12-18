from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.entra_mfa_integration import EntraMfaIntegration





T = TypeVar("T", bound="UpdateOtpIntegrationResponse200")



@_attrs_define
class UpdateOtpIntegrationResponse200:
    """ 
        Attributes:
            result (EntraMfaIntegration | Unset): An Entra MFA integration: one Microsoft Entra tenant whose sign-in codes
                we send, for your account or one of your end users.
     """

    result: EntraMfaIntegration | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.entra_mfa_integration import EntraMfaIntegration # noqa: PLC0415
        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.entra_mfa_integration import EntraMfaIntegration # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: EntraMfaIntegration | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = EntraMfaIntegration.from_dict(_result)




        update_otp_integration_response_200 = cls(
            result=result,
        )


        update_otp_integration_response_200.additional_properties = d
        return update_otp_integration_response_200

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
