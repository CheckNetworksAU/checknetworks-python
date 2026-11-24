from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="SendSmsBody")



@_attrs_define
class SendSmsBody:
    """ 
        Attributes:
            from_ (str): The sender — an E.164 number that is an SMS-enabled DID on your account, or another sender (ported
                number or alphanumeric Sender ID) approved for your account. Example: 61485907777.
            to (str): The recipient number in E.164 format. Example: 61412345678.
            message (str): The body of the SMS message, up to 1600 characters. A longer body is rejected with `422` — that
                ceiling has always been enforced and was simply never published (#3102). A message over one segment is sent and
                billed as several: 160 characters per segment in plain GSM text, or 70 if it contains any character outside that
                set (emoji, most accented letters), and one fewer per segment once the message is long enough to be
                concatenated. Example: Hello from Check Networks!.
     """

    from_: str
    to: str
    message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        message = self.message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "from": from_,
            "to": to,
            "message": message,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = d.pop("from")

        to = d.pop("to")

        message = d.pop("message")

        send_sms_body = cls(
            from_=from_,
            to=to,
            message=message,
        )


        send_sms_body.additional_properties = d
        return send_sms_body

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
