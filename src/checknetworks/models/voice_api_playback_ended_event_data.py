from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_playback_ended_event_data_reason import check_voice_api_playback_ended_event_data_reason
from ..models.voice_api_playback_ended_event_data_reason import VoiceApiPlaybackEndedEventDataReason
from typing import cast






T = TypeVar("T", bound="VoiceApiPlaybackEndedEventData")



@_attrs_define
class VoiceApiPlaybackEndedEventData:
    """ 
        Attributes:
            reason (VoiceApiPlaybackEndedEventDataReason): `completed`: played to its end, every time you asked. `stopped`:
                by `play/stop`, or another command took its place. `failed`: we could not fetch or play the file. `hangup`: the
                call ended.
     """

    reason: VoiceApiPlaybackEndedEventDataReason
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        reason: str = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = check_voice_api_playback_ended_event_data_reason(d.pop("reason"))




        voice_api_playback_ended_event_data = cls(
            reason=reason,
        )


        voice_api_playback_ended_event_data.additional_properties = d
        return voice_api_playback_ended_event_data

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
