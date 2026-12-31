from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_call_bridged_event_data_outcome import check_voice_api_call_bridged_event_data_outcome
from ..models.voice_api_call_bridged_event_data_outcome import VoiceApiCallBridgedEventDataOutcome
from typing import cast






T = TypeVar("T", bound="VoiceApiCallBridgedEventData")



@_attrs_define
class VoiceApiCallBridgedEventData:
    """ 
        Attributes:
            other_call_id (str): The call it was joined to.
            outcome (VoiceApiCallBridgedEventDataOutcome): `connected`: the two are joined. `failed`: they could not be.
                `ended`: they are joined no longer.
     """

    other_call_id: str
    outcome: VoiceApiCallBridgedEventDataOutcome
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        other_call_id = self.other_call_id

        outcome: str = self.outcome


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "otherCallId": other_call_id,
            "outcome": outcome,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        other_call_id = d.pop("otherCallId")

        outcome = check_voice_api_call_bridged_event_data_outcome(d.pop("outcome"))




        voice_api_call_bridged_event_data = cls(
            other_call_id=other_call_id,
            outcome=outcome,
        )


        voice_api_call_bridged_event_data.additional_properties = d
        return voice_api_call_bridged_event_data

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
