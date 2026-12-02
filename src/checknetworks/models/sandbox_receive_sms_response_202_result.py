from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sandbox_receive_sms_response_202_result_status import check_sandbox_receive_sms_response_202_result_status
from ..models.sandbox_receive_sms_response_202_result_status import SandboxReceiveSmsResponse202ResultStatus
from typing import cast






T = TypeVar("T", bound="SandboxReceiveSmsResponse202Result")



@_attrs_define
class SandboxReceiveSmsResponse202Result:
    """ 
        Attributes:
            to (str):  Example: 61491571000.
            from_ (str):  Example: 61491570006.
            status (SandboxReceiveSmsResponse202ResultStatus):
     """

    to: str
    from_: str
    status: SandboxReceiveSmsResponse202ResultStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        to = self.to

        from_ = self.from_

        status: str = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "to": to,
            "from": from_,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to = d.pop("to")

        from_ = d.pop("from")

        status = check_sandbox_receive_sms_response_202_result_status(d.pop("status"))




        sandbox_receive_sms_response_202_result = cls(
            to=to,
            from_=from_,
            status=status,
        )


        sandbox_receive_sms_response_202_result.additional_properties = d
        return sandbox_receive_sms_response_202_result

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
