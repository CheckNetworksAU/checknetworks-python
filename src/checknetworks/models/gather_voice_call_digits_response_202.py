from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.voice_api_command_accepted import VoiceApiCommandAccepted





T = TypeVar("T", bound="GatherVoiceCallDigitsResponse202")



@_attrs_define
class GatherVoiceCallDigitsResponse202:
    """ 
        Attributes:
            result (VoiceApiCommandAccepted): A command we have taken. What came of it is an event.
     """

    result: VoiceApiCommandAccepted
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_api_command_accepted import VoiceApiCommandAccepted # noqa: PLC0415
        result = self.result.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "result": result,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_api_command_accepted import VoiceApiCommandAccepted # noqa: PLC0415
        d = dict(src_dict)
        result = VoiceApiCommandAccepted.from_dict(d.pop("result"))




        gather_voice_call_digits_response_202 = cls(
            result=result,
        )


        gather_voice_call_digits_response_202.additional_properties = d
        return gather_voice_call_digits_response_202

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
