from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.sms_sender import SmsSender





T = TypeVar("T", bound="SendSmsSenderCodeResponse200")



@_attrs_define
class SendSmsSenderCodeResponse200:
    """ 
        Attributes:
            result (SmsSender): A sender your account has asked for or holds. It is a number you control, or a sender ID of
                3 to 11 letters and digits. We approve numbers you hold with us automatically. Our team checks anything else
                first, and for any other number you first enter a code we text to it.
     """

    result: SmsSender
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.sms_sender import SmsSender # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sms_sender import SmsSender # noqa: PLC0415
        d = dict(src_dict)
        result = SmsSender.from_dict(d.pop("result"))




        send_sms_sender_code_response_200 = cls(
            result=result,
        )


        send_sms_sender_code_response_200.additional_properties = d
        return send_sms_sender_code_response_200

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
