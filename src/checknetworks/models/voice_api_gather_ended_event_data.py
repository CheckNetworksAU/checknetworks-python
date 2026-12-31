from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_gather_ended_event_data_reason import check_voice_api_gather_ended_event_data_reason
from ..models.voice_api_gather_ended_event_data_reason import VoiceApiGatherEndedEventDataReason
from typing import cast






T = TypeVar("T", bound="VoiceApiGatherEndedEventData")



@_attrs_define
class VoiceApiGatherEndedEventData:
    """ 
        Attributes:
            digits (str): The keys pressed, without the terminator. Empty when none were.
            reason (VoiceApiGatherEndedEventDataReason): `completed`: `maxDigits` reached. `terminator`: a terminator was
                pressed. `timeout`: the wait for a key ran out, or a transfer began. `hangup`: the call ended.
     """

    digits: str
    reason: VoiceApiGatherEndedEventDataReason
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        digits = self.digits

        reason: str = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "digits": digits,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        digits = d.pop("digits")

        reason = check_voice_api_gather_ended_event_data_reason(d.pop("reason"))




        voice_api_gather_ended_event_data = cls(
            digits=digits,
            reason=reason,
        )


        voice_api_gather_ended_event_data.additional_properties = d
        return voice_api_gather_ended_event_data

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
