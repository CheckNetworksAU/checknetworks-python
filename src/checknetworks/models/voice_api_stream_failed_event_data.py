from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_stream_failed_event_data_reason import check_voice_api_stream_failed_event_data_reason
from ..models.voice_api_stream_failed_event_data_reason import VoiceApiStreamFailedEventDataReason
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="VoiceApiStreamFailedEventData")



@_attrs_define
class VoiceApiStreamFailedEventData:
    """ 
        Attributes:
            stream_id (UUID): The stream, as `stream/start` answered it.
            reason (VoiceApiStreamFailedEventDataReason): `connect`: we could not open your WebSocket. `closed`: it closed,
                or went silent for 20 seconds. `capacity`: we had no room for another stream, so try again. `audio`: the audio
                could not be set up.
            detail (str | Unset): More about the failure, in words. It may change, so do not branch on it.
     """

    stream_id: UUID
    reason: VoiceApiStreamFailedEventDataReason
    detail: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        stream_id = str(self.stream_id)

        reason: str = self.reason

        detail = self.detail


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "streamId": stream_id,
            "reason": reason,
        })
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stream_id = UUID(d.pop("streamId"))




        reason = check_voice_api_stream_failed_event_data_reason(d.pop("reason"))




        detail = d.pop("detail", UNSET)

        voice_api_stream_failed_event_data = cls(
            stream_id=stream_id,
            reason=reason,
            detail=detail,
        )


        voice_api_stream_failed_event_data.additional_properties = d
        return voice_api_stream_failed_event_data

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
