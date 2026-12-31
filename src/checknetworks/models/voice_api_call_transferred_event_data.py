from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_call_transferred_event_data_outcome import check_voice_api_call_transferred_event_data_outcome
from ..models.voice_api_call_transferred_event_data_outcome import VoiceApiCallTransferredEventDataOutcome
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="VoiceApiCallTransferredEventData")



@_attrs_define
class VoiceApiCallTransferredEventData:
    """ 
        Attributes:
            to (str): The number transferred to.
            outcome (VoiceApiCallTransferredEventDataOutcome): `connected`: the number answered. `failed`: it did not, and
                the application still holds the caller. `ended`: a connected transfer is over, and `voice.call.hangup` follows.
            cause (str | Unset): Why it failed or ended, as `voice.call.hangup` names causes. Empty when there is none to
                give.
     """

    to: str
    outcome: VoiceApiCallTransferredEventDataOutcome
    cause: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        to = self.to

        outcome: str = self.outcome

        cause = self.cause


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "to": to,
            "outcome": outcome,
        })
        if cause is not UNSET:
            field_dict["cause"] = cause

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to = d.pop("to")

        outcome = check_voice_api_call_transferred_event_data_outcome(d.pop("outcome"))




        cause = d.pop("cause", UNSET)

        voice_api_call_transferred_event_data = cls(
            to=to,
            outcome=outcome,
            cause=cause,
        )


        voice_api_call_transferred_event_data.additional_properties = d
        return voice_api_call_transferred_event_data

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
