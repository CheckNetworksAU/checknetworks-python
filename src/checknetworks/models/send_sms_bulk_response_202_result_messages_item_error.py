from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="SendSmsBulkResponse202ResultMessagesItemError")



@_attrs_define
class SendSmsBulkResponse202ResultMessagesItemError:
    """ Why the number was refused, when it is `rejected`.

        Attributes:
            code (str): The code `POST /sms` would have answered with, as the `Error` schema lists them. Example:
                validation_failed.
            reason (str):  Example: to Must Be An E.164 Number.
     """

    code: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code = self.code

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "code": code,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        reason = d.pop("reason")

        send_sms_bulk_response_202_result_messages_item_error = cls(
            code=code,
            reason=reason,
        )


        send_sms_bulk_response_202_result_messages_item_error.additional_properties = d
        return send_sms_bulk_response_202_result_messages_item_error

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
