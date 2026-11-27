from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.send_sms_bulk_response_202_result_messages_item_status import check_send_sms_bulk_response_202_result_messages_item_status
from ..models.send_sms_bulk_response_202_result_messages_item_status import SendSmsBulkResponse202ResultMessagesItemStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.send_sms_bulk_response_202_result_messages_item_error import SendSmsBulkResponse202ResultMessagesItemError





T = TypeVar("T", bound="SendSmsBulkResponse202ResultMessagesItem")



@_attrs_define
class SendSmsBulkResponse202ResultMessagesItem:
    """ 
        Attributes:
            to (str): The number as you listed it.
            status (SendSmsBulkResponse202ResultMessagesItemStatus):
            message_id (str | Unset): The message's id, when it is `pending`.
            status_reason (str | Unset): Present when the message needs more than "pending" to explain it, most often that
                it is held for review. Example: Held for review before sending..
            error (SendSmsBulkResponse202ResultMessagesItemError | Unset): Why the number was refused, when it is
                `rejected`.
     """

    to: str
    status: SendSmsBulkResponse202ResultMessagesItemStatus
    message_id: str | Unset = UNSET
    status_reason: str | Unset = UNSET
    error: SendSmsBulkResponse202ResultMessagesItemError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.send_sms_bulk_response_202_result_messages_item_error import SendSmsBulkResponse202ResultMessagesItemError # noqa: PLC0415
        to = self.to

        status: str = self.status

        message_id = self.message_id

        status_reason = self.status_reason

        error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "to": to,
            "status": status,
        })
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.send_sms_bulk_response_202_result_messages_item_error import SendSmsBulkResponse202ResultMessagesItemError # noqa: PLC0415
        d = dict(src_dict)
        to = d.pop("to")

        status = check_send_sms_bulk_response_202_result_messages_item_status(d.pop("status"))




        message_id = d.pop("messageId", UNSET)

        status_reason = d.pop("statusReason", UNSET)

        _error = d.pop("error", UNSET)
        error: SendSmsBulkResponse202ResultMessagesItemError | Unset
        if isinstance(_error,  Unset):
            error = UNSET
        else:
            error = SendSmsBulkResponse202ResultMessagesItemError.from_dict(_error)




        send_sms_bulk_response_202_result_messages_item = cls(
            to=to,
            status=status,
            message_id=message_id,
            status_reason=status_reason,
            error=error,
        )


        send_sms_bulk_response_202_result_messages_item.additional_properties = d
        return send_sms_bulk_response_202_result_messages_item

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
