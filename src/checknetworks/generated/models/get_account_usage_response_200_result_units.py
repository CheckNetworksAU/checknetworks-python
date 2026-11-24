from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="GetAccountUsageResponse200ResultUnits")



@_attrs_define
class GetAccountUsageResponse200ResultUnits:
    """ 
        Attributes:
            voice_minutes (int):
            voice_calls (int):
            data_down_bytes (int): Bytes sent to your services.
            data_up_bytes (int): Bytes sent from your services.
            sms_messages (int): SMS messages sent, counting each part of a long message.
     """

    voice_minutes: int
    voice_calls: int
    data_down_bytes: int
    data_up_bytes: int
    sms_messages: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        voice_minutes = self.voice_minutes

        voice_calls = self.voice_calls

        data_down_bytes = self.data_down_bytes

        data_up_bytes = self.data_up_bytes

        sms_messages = self.sms_messages


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "voiceMinutes": voice_minutes,
            "voiceCalls": voice_calls,
            "dataDownBytes": data_down_bytes,
            "dataUpBytes": data_up_bytes,
            "smsMessages": sms_messages,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        voice_minutes = d.pop("voiceMinutes")

        voice_calls = d.pop("voiceCalls")

        data_down_bytes = d.pop("dataDownBytes")

        data_up_bytes = d.pop("dataUpBytes")

        sms_messages = d.pop("smsMessages")

        get_account_usage_response_200_result_units = cls(
            voice_minutes=voice_minutes,
            voice_calls=voice_calls,
            data_down_bytes=data_down_bytes,
            data_up_bytes=data_up_bytes,
            sms_messages=sms_messages,
        )


        get_account_usage_response_200_result_units.additional_properties = d
        return get_account_usage_response_200_result_units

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
