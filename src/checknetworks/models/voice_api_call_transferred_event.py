from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.voice_api_call_transferred_event_type import check_voice_api_call_transferred_event_type
from ..models.voice_api_call_transferred_event_type import VoiceApiCallTransferredEventType
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.voice_api_call_transferred_event_data import VoiceApiCallTransferredEventData





T = TypeVar("T", bound="VoiceApiCallTransferredEvent")



@_attrs_define
class VoiceApiCallTransferredEvent:
    """ What came of a `transfer` command. One is sent when the other number answers or fails, and one more when a connected
    transfer ends.

        Example:
            {'eventId': '1b8d7c6a-4e3f-4a2b-9c1d-8e7f6a5b4c05', 'type': 'voice.call.transferred', 'callId':
                '5b0c7d1e-91f4-4a0b-8f5e-2f8c1b7a6d30', 'applicationId': '6b1f3c52-8d0e-4a57-9f0b-2c4de17a90b3', 'sequence': 5,
                'occurredAt': '2026-12-28T01:02:31.700Z', 'data': {'to': '61412345678', 'outcome': 'failed', 'cause':
                'NO_ANSWER'}}

        Attributes:
            event_id (UUID): Unique for each event, and the same on every attempt to deliver it. Use it to ignore repeats.
            type_ (VoiceApiCallTransferredEventType):
            call_id (str): The call it is about. The call's commands take it.
            application_id (UUID): The application holding the call, as `GET /voice/applications` names it.
            sequence (int): The event's place in its call, counting up from 1. Events can arrive out of order. Put a call's
                events in order by this.
            occurred_at (datetime.datetime): When it happened, in UTC to the millisecond.
            data (VoiceApiCallTransferredEventData):
     """

    event_id: UUID
    type_: VoiceApiCallTransferredEventType
    call_id: str
    application_id: UUID
    sequence: int
    occurred_at: datetime.datetime
    data: VoiceApiCallTransferredEventData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.voice_api_call_transferred_event_data import VoiceApiCallTransferredEventData # noqa: PLC0415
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
        from ..models.voice_api_call_transferred_event_data import VoiceApiCallTransferredEventData # noqa: PLC0415
        d = dict(src_dict)
        event_id = UUID(d.pop("eventId"))




        type_ = check_voice_api_call_transferred_event_type(d.pop("type"))




        call_id = d.pop("callId")

        application_id = UUID(d.pop("applicationId"))




        sequence = d.pop("sequence")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))




        data = VoiceApiCallTransferredEventData.from_dict(d.pop("data"))




        voice_api_call_transferred_event = cls(
            event_id=event_id,
            type_=type_,
            call_id=call_id,
            application_id=application_id,
            sequence=sequence,
            occurred_at=occurred_at,
            data=data,
        )


        voice_api_call_transferred_event.additional_properties = d
        return voice_api_call_transferred_event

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
