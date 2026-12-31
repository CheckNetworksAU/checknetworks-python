from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_call_initiated_event_data_direction import check_voice_api_call_initiated_event_data_direction
from ..models.voice_api_call_initiated_event_data_direction import VoiceApiCallInitiatedEventDataDirection
from typing import cast






T = TypeVar("T", bound="VoiceApiCallInitiatedEventData")



@_attrs_define
class VoiceApiCallInitiatedEventData:
    """ 
        Attributes:
            direction (VoiceApiCallInitiatedEventDataDirection): `inbound` for a call to one of your numbers. `outbound` for
                one you started.
            from_ (str): The caller's number, in E.164 with no `+`. Empty when the caller withheld it.
            to (str): The number called, in E.164 with no `+`.
     """

    direction: VoiceApiCallInitiatedEventDataDirection
    from_: str
    to: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        direction: str = self.direction

        from_ = self.from_

        to = self.to


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "direction": direction,
            "from": from_,
            "to": to,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        direction = check_voice_api_call_initiated_event_data_direction(d.pop("direction"))




        from_ = d.pop("from")

        to = d.pop("to")

        voice_api_call_initiated_event_data = cls(
            direction=direction,
            from_=from_,
            to=to,
        )


        voice_api_call_initiated_event_data.additional_properties = d
        return voice_api_call_initiated_event_data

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
