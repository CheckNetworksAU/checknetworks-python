from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_call_hangup_event_data_by import check_voice_api_call_hangup_event_data_by
from ..models.voice_api_call_hangup_event_data_by import VoiceApiCallHangupEventDataBy
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="VoiceApiCallHangupEventData")



@_attrs_define
class VoiceApiCallHangupEventData:
    """ 
        Attributes:
            cause (str): Why it ended, such as `NORMAL_CLEARING`, `USER_BUSY`, `NO_ANSWER` or `ORIGINATOR_CANCEL`.
                `NETWORK_OUT_OF_ORDER` with `by` `platform` means we lost the call. `NO_USER_RESPONSE` with `by` `platform` on a
                call that was never answered means your software did not take it within 10 seconds, so it went to the number's
                next route. Example: NORMAL_CLEARING.
            by (VoiceApiCallHangupEventDataBy): Who ended it. `caller` is the other party, `application` your `hangup`
                command, and `platform` our network.
            sip_code (int | None | Unset): The SIP response the call ended with. Null when it had none.
            duration_seconds (int | Unset): How long it was answered for. Left out when we lost the call.
     """

    cause: str
    by: VoiceApiCallHangupEventDataBy
    sip_code: int | None | Unset = UNSET
    duration_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cause = self.cause

        by: str = self.by

        sip_code: int | None | Unset
        if isinstance(self.sip_code, Unset):
            sip_code = UNSET
        else:
            sip_code = self.sip_code

        duration_seconds = self.duration_seconds


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cause": cause,
            "by": by,
        })
        if sip_code is not UNSET:
            field_dict["sipCode"] = sip_code
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cause = d.pop("cause")

        by = check_voice_api_call_hangup_event_data_by(d.pop("by"))




        def _parse_sip_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sip_code = _parse_sip_code(d.pop("sipCode", UNSET))


        duration_seconds = d.pop("durationSeconds", UNSET)

        voice_api_call_hangup_event_data = cls(
            cause=cause,
            by=by,
            sip_code=sip_code,
            duration_seconds=duration_seconds,
        )


        voice_api_call_hangup_event_data.additional_properties = d
        return voice_api_call_hangup_event_data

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
