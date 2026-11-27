from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.send_sms_bulk_response_202_result import SendSmsBulkResponse202Result





T = TypeVar("T", bound="SendSmsBulkResponse202")



@_attrs_define
class SendSmsBulkResponse202:
    """ 
        Example:
            {'result': {'accepted': 1, 'rejected': 1, 'messages': [{'to': '61412345678', 'status': 'pending', 'messageId':
                '0b9c6f3e-2a51-4d47-9a3e-7c1f2d8e4b10'}, {'to': 'not-a-number', 'status': 'rejected', 'error': {'code':
                'validation_failed', 'reason': 'to Must Be An E.164 Number'}}]}}

        Attributes:
            result (SendSmsBulkResponse202Result | Unset):
     """

    result: SendSmsBulkResponse202Result | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.send_sms_bulk_response_202_result import SendSmsBulkResponse202Result # noqa: PLC0415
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
        from ..models.send_sms_bulk_response_202_result import SendSmsBulkResponse202Result # noqa: PLC0415
        d = dict(src_dict)
        _result = d.pop("result", UNSET)
        result: SendSmsBulkResponse202Result | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = SendSmsBulkResponse202Result.from_dict(_result)




        send_sms_bulk_response_202 = cls(
            result=result,
        )


        send_sms_bulk_response_202.additional_properties = d
        return send_sms_bulk_response_202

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
