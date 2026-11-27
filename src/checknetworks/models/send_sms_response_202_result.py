from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.send_sms_response_202_result_status import check_send_sms_response_202_result_status
from ..models.send_sms_response_202_result_status import SendSmsResponse202ResultStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SendSmsResponse202Result")



@_attrs_define
class SendSmsResponse202Result:
    """ 
        Attributes:
            message_id (str | Unset): A unique identifier for the message.
            status (SendSmsResponse202ResultStatus | Unset):
            status_reason (str | Unset): Present when the message needs more than "pending" to explain it — most often that
                it is held for review. Example: Held for review before sending..
     """

    message_id: str | Unset = UNSET
    status: SendSmsResponse202ResultStatus | Unset = UNSET
    status_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        message_id = self.message_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        status_reason = self.status_reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if status is not UNSET:
            field_dict["status"] = status
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message_id = d.pop("messageId", UNSET)

        _status = d.pop("status", UNSET)
        status: SendSmsResponse202ResultStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_send_sms_response_202_result_status(_status)




        status_reason = d.pop("statusReason", UNSET)

        send_sms_response_202_result = cls(
            message_id=message_id,
            status=status,
            status_reason=status_reason,
        )


        send_sms_response_202_result.additional_properties = d
        return send_sms_response_202_result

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
