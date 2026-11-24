from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.hang_up_call_response_202_result_status import check_hang_up_call_response_202_result_status
from ..models.hang_up_call_response_202_result_status import HangUpCallResponse202ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="HangUpCallResponse202Result")



@_attrs_define
class HangUpCallResponse202Result:
    """ 
        Attributes:
            call_id (str | Unset):
            status (HangUpCallResponse202ResultStatus | Unset):
     """

    call_id: str | Unset = UNSET
    status: HangUpCallResponse202ResultStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        call_id = self.call_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if call_id is not UNSET:
            field_dict["callId"] = call_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        call_id = d.pop("callId", UNSET)

        _status = d.pop("status", UNSET)
        status: HangUpCallResponse202ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_hang_up_call_response_202_result_status(_status)




        hang_up_call_response_202_result = cls(
            call_id=call_id,
            status=status,
        )


        hang_up_call_response_202_result.additional_properties = d
        return hang_up_call_response_202_result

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
