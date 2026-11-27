from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="SendSmsBulkBody")



@_attrs_define
class SendSmsBulkBody:
    """ 
        Attributes:
            from_ (str): The sender, as for `POST /sms`. Example: 61485907777.
            to (list[str]): The numbers to send to, each in E.164 format. At most 100. Example: ['61412345678',
                '61412345679'].
            message (str): The body, sent to every number. It is up to 1600 characters. Each number is billed per segment,
                as for `POST /sms`. Example: Your service is back up..
     """

    from_: str
    to: list[str]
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

        to = cast(list[str], d.pop("to"))


        message = d.pop("message")

        send_sms_bulk_body = cls(
            from_=from_,
            to=to,
            message=message,
        )


        send_sms_bulk_body.additional_properties = d
        return send_sms_bulk_body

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
