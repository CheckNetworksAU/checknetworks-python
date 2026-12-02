from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.sandbox_receive_sms_response_202_result import SandboxReceiveSmsResponse202Result





T = TypeVar("T", bound="SandboxReceiveSmsResponse202")



@_attrs_define
class SandboxReceiveSmsResponse202:
    """ 
        Attributes:
            result (SandboxReceiveSmsResponse202Result):
     """

    result: SandboxReceiveSmsResponse202Result
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.sandbox_receive_sms_response_202_result import SandboxReceiveSmsResponse202Result # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_receive_sms_response_202_result import SandboxReceiveSmsResponse202Result # noqa: PLC0415
        d = dict(src_dict)
        result = SandboxReceiveSmsResponse202Result.from_dict(d.pop("result"))




        sandbox_receive_sms_response_202 = cls(
            result=result,
        )


        sandbox_receive_sms_response_202.additional_properties = d
        return sandbox_receive_sms_response_202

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
