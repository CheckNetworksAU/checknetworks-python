from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_call_bridged_event_type import check_voice_api_call_bridged_event_type
from ..models.voice_api_call_bridged_event_type import VoiceApiCallBridgedEventType
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.voice_api_call_bridged_event_data import VoiceApiCallBridgedEventData





T = TypeVar("T", bound="VoiceApiCallBridgedEvent")



@_attrs_define
class VoiceApiCallBridgedEvent:
    """ What came of a `bridge` command. Both calls get one when they are joined, and one when they part.

        Example:
            {'eventId': '6a5b4c3d-2e1f-4d0c-8b9a-7f6e5d4c3b06', 'type': 'voice.call.bridged', 'callId':
                '5b0c7d1e-91f4-4a0b-8f5e-2f8c1b7a6d30', 'applicationId': '6b1f3c52-8d0e-4a57-9f0b-2c4de17a90b3', 'sequence': 6,
                'occurredAt': '2026-12-28T01:02:50.010Z', 'data': {'otherCallId': 'c4a1e6b7-52d8-4f39-9e0c-1d7b8a2f3e44',
                'outcome': 'connected'}}

        Attributes:
            event_id (UUID): Unique for each event, and the same on every attempt to deliver it. Use it to ignore repeats.
            type_ (VoiceApiCallBridgedEventType):
            call_id (str): The call it is about. The call's commands take it.
            application_id (UUID): The application holding the call, as `GET /voice/applications` names it.
            sequence (int): The event's place in its call, counting up from 1. Events can arrive out of order. Put a call's
                events in order by this.
            occurred_at (datetime.datetime): When it happened, in UTC to the millisecond.
            data (VoiceApiCallBridgedEventData):
     """

    event_id: UUID
    type_: VoiceApiCallBridgedEventType
    call_id: str
    application_id: UUID
    sequence: int
    occurred_at: datetime.datetime
    data: VoiceApiCallBridgedEventData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_api_call_bridged_event_data import VoiceApiCallBridgedEventData # noqa: PLC0415
        event_id = str(self.event_id)

        type_: str = self.type_

        call_id = self.call_id

        application_id = str(self.application_id)

        sequence = self.sequence

        occurred_at = self.occurred_at.isoformat()

        data = self.data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "eventId": event_id,
            "type": type_,
            "callId": call_id,
            "applicationId": application_id,
            "sequence": sequence,
            "occurredAt": occurred_at,
            "data": data,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.voice_api_call_bridged_event_data import VoiceApiCallBridgedEventData # noqa: PLC0415
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        type_ = check_voice_api_call_bridged_event_type(d.pop("type"))




        call_id = d.pop("callId")

        application_id = UUID(d.pop("applicationId"))




        sequence = d.pop("sequence")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        data = VoiceApiCallBridgedEventData.from_dict(d.pop("data"))




        voice_api_call_bridged_event = cls(
            event_id=event_id,
            type_=type_,
            call_id=call_id,
            application_id=application_id,
            sequence=sequence,
            occurred_at=occurred_at,
            data=data,
        )


        voice_api_call_bridged_event.additional_properties = d
        return voice_api_call_bridged_event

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
