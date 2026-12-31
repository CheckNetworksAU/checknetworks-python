from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_command_accepted_status import check_voice_api_command_accepted_status
from ..models.voice_api_command_accepted_status import VoiceApiCommandAcceptedStatus
from typing import cast






T = TypeVar("T", bound="VoiceApiCommandAccepted")



@_attrs_define
class VoiceApiCommandAccepted:
    """ A command we have taken. What came of it is an event.

        Attributes:
            call_id (str): The call the command is for. Example: 5b0c7d1e-91f4-4a0b-8f5e-2f8c1b7a6d30.
            status (VoiceApiCommandAcceptedStatus):
     """

    call_id: str
    status: VoiceApiCommandAcceptedStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        call_id = self.call_id

        status: str = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "callId": call_id,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        call_id = d.pop("callId")

        status = check_voice_api_command_accepted_status(d.pop("status"))




        voice_api_command_accepted = cls(
            call_id=call_id,
            status=status,
        )


        voice_api_command_accepted.additional_properties = d
        return voice_api_command_accepted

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
