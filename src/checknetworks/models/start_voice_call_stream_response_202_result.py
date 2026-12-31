from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.start_voice_call_stream_response_202_result_status import check_start_voice_call_stream_response_202_result_status
from ..models.start_voice_call_stream_response_202_result_status import StartVoiceCallStreamResponse202ResultStatus
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="StartVoiceCallStreamResponse202Result")



@_attrs_define
class StartVoiceCallStreamResponse202Result:
    """ 
        Attributes:
            call_id (str): The call the command is for.
            status (StartVoiceCallStreamResponse202ResultStatus):
            stream_id (UUID): The stream's id. Its events and its messages carry it.
     """

    call_id: str
    status: StartVoiceCallStreamResponse202ResultStatus
    stream_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        call_id = self.call_id

        status: str = self.status

        stream_id = str(self.stream_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "callId": call_id,
            "status": status,
            "streamId": stream_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        call_id = d.pop("callId")

        status = check_start_voice_call_stream_response_202_result_status(d.pop("status"))




        stream_id = UUID(d.pop("streamId"))




        start_voice_call_stream_response_202_result = cls(
            call_id=call_id,
            status=status,
            stream_id=stream_id,
        )


        start_voice_call_stream_response_202_result.additional_properties = d
        return start_voice_call_stream_response_202_result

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
