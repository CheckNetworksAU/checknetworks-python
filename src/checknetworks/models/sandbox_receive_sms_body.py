from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SandboxReceiveSmsBody")



@_attrs_define
class SandboxReceiveSmsBody:
    """ 
        Attributes:
            to (str): One of your sandbox account's mobile numbers, in `61…` form. Example: 61491571000.
            message (str):  Example: Hello from the sandbox.
            from_ (str | Unset): The number the message comes from. One of the 30 numbers ACMA lists for documentation.
                Defaults to `61491570006`. Example: 61491570006.
     """

    to: str
    message: str
    from_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        to = self.to

        message = self.message

        from_ = self.from_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "to": to,
            "message": message,
        })
        if from_ is not UNSET:
            field_dict["from"] = from_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to = d.pop("to")

        message = d.pop("message")

        from_ = d.pop("from", UNSET)

        sandbox_receive_sms_body = cls(
            to=to,
            message=message,
            from_=from_,
        )


        sandbox_receive_sms_body.additional_properties = d
        return sandbox_receive_sms_body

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
